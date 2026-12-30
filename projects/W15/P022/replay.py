"""在无图形且未安装 Isaac Gym 的环境运行官方 XBot-L Sim2Sim。"""

import importlib
import itertools
import json
import os
import runpy
import sys
import types
import unittest
from contextlib import contextmanager
from pathlib import Path
from unittest.mock import patch

import mujoco
import mujoco_viewer
import numpy as np
import torch
import tqdm


ROOT = Path(os.environ["EW_ROOT"])
PROJECT = ROOT / "upstream/W15/P022"
SCRIPT = PROJECT / "humanoid/scripts/sim2sim.py"
CHECKPOINT = PROJECT / "logs/XBot_ppo/exported/policies/policy_example.pt"
STEPS = 2000


@contextmanager
def expose_simulation_config():
    """暴露仓库原始配置，不执行包入口的 Isaac Gym 训练注册。"""
    sys.path.insert(0, str(PROJECT))
    env_package = types.ModuleType("humanoid.envs")
    env_package.__path__ = [str(PROJECT / "humanoid/envs")]
    with patch.dict(sys.modules, {"humanoid.envs": env_package}):
        config = importlib.import_module("humanoid.envs.custom.humanoid_config")
        env_package.XBotLCfg = config.XBotLCfg
        yield config.XBotLCfg


def run_official():
    """挂接上游脚本的可视化、设备映射和步数上限并保存实际轨迹。"""
    load_model = torch.jit.load
    log = {"observations": [], "states": []}

    def limit_loop(iterable, **_kwargs):
        """用固定步数结束上游进度迭代器。"""
        return itertools.islice(iterable, STEPS)

    def create_viewer(model, data):
        """采集基座、角度和扭矩，不创建图形窗口。"""
        origin = model.body("base_link").pos.copy()

        def record():
            inverse = np.empty(4)
            velocity = np.empty(3)
            mujoco.mju_negQuat(inverse, data.qpos[3:7])
            mujoco.mju_rotVecQuat(velocity, data.qvel[:3], inverse)
            log["states"].append(np.r_[data.time, origin + data.qpos[:3], velocity, data.ctrl])
        return types.SimpleNamespace(render=record, close=lambda: None)

    def load_on_cpu(path):
        """调用相同 TorchScript 模型并记录输入、输出维度。"""
        model = load_model(path, map_location="cpu")

        def predict(observation):
            action = model(observation)
            log["observations"].append((list(observation.shape), list(action.shape)))
            return action

        return predict

    with (
        expose_simulation_config(),
        patch.object(mujoco_viewer, "MujocoViewer", create_viewer),
        patch.object(tqdm, "tqdm", limit_loop),
        patch.object(torch.jit, "load", load_on_cpu),
        patch.object(sys, "argv", [str(SCRIPT), "--load_model", str(CHECKPOINT)]),
        torch.inference_mode(),
    ):
        state = runpy.run_path(str(SCRIPT), run_name="__main__")
    return np.stack(log["states"]), log["observations"], state


def write_metrics(states, observations, cfg, speed):
    """保留步频、速度跟踪、基座位移和上游控制限幅。"""
    assert states.shape == (STEPS, 19) and np.isfinite(states).all()
    assert len(observations) == 200 and all(x == ([1, 705], [1, 12]) for x in observations)
    assert np.all(np.diff(states[:, 0]) > 0.0)
    peak = float(np.abs(states[:, -12:]).max())
    assert peak <= float(cfg.robot_config.tau_limit.max())
    metrics = {
        "steps": STEPS, "sim_time_s": float(states[-1, 0]),
        "physics_dt_s": cfg.sim_config.dt, "policy_dt_s": cfg.sim_config.dt * cfg.sim_config.decimation,
        "policy_updates": len(observations), "observation_dim": 705, "action_dim": 12,
        "base_xyz_displacement_m": (states[-1, 1:4] - states[0, 1:4]).tolist(),
        "base_height_range_m": [float(states[:, 3].min()), float(states[:, 3].max())],
        "body_x_rms_tracking_error_m_s": float(np.sqrt(np.mean((states[:, 4] - speed) ** 2))),
        "peak_commanded_torque_nm": peak,
    }
    output = Path(os.environ["EW_RUN_DIR"])
    np.save(output / "trajectory.npy", states, allow_pickle=False)
    (output / "metrics.json").write_text(json.dumps(metrics, indent=2) + "\n")
    print(json.dumps(metrics))


class Contracts(unittest.TestCase):
    """检查 XBot-L 姿态转换和发布模型的输入维度边界。"""

    def test_quaternion_and_position_error(self):
        """单位四元数转换为零欧拉角，等位姿等速度时 PD 为零。"""
        with expose_simulation_config():
            functions = runpy.run_path(str(SCRIPT))
        np.testing.assert_allclose(functions["quaternion_to_euler_array"]([0.0, 0.0, 0.0, 1.0]), 0)
        q = np.arange(12, dtype=np.double)
        np.testing.assert_allclose(functions["pd_control"](q, q, q, q, q, q), 0)

    def test_policy_shapes(self):
        """705 维观察产生 12 关节量，少一个历史值时报形状错误。"""
        policy = torch.jit.load(str(CHECKPOINT), map_location="cpu")
        with torch.inference_mode():
            act = policy(torch.zeros(1, 705))
            self.assertEqual(tuple(act.shape), (1, 12))
            self.assertTrue(torch.isfinite(act).all())
            with self.assertRaisesRegex((torch.jit.Error, RuntimeError), "shapes cannot be multiplied"):
                policy(torch.zeros(1, 704))


if __name__ == "__main__":
    torch.set_num_threads(2)
    if sys.argv[1:] == ["--contract"]:
        unittest.main(argv=[sys.argv[0]], verbosity=2)
    else:
        frames, observations, namespace = run_official()
        write_metrics(frames, observations, namespace["Sim2simCfg"], namespace["cmd"].vx)
