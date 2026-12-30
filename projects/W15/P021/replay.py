"""通过无窗口适配运行 Unitree 官方 G1 MuJoCo 脚本。"""

import json
import os
import runpy
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

import mujoco
import mujoco.viewer
import numpy as np
import torch


ROOT = Path(os.environ["EW_ROOT"])
PROJECT = ROOT / "upstream/W15/P021"
SCRIPT = PROJECT / "deploy/deploy_mujoco/deploy_mujoco.py"
CHECKPOINT = PROJECT / "deploy/pre_train/g1/motion.pt"
STEPS = 1000


class HeadlessViewer:
    """把官方界面的控制权限定在固定物理步数并保存观测。"""

    def __init__(self, model, data):
        self.model = model
        self.data = data
        self.records = []

    def __enter__(self):
        return self

    def __exit__(self, *_args):
        return False

    def is_running(self):
        """以 sim 步数控制退出，每步同步一次。"""
        return len(self.records) < STEPS

    def sync(self):
        """读取基座位姿、机身坐标速度和执行器力。"""
        inverse = np.empty(4)
        local_velocity = np.empty(3)
        mujoco.mju_negQuat(inverse, self.data.qpos[3:7])
        mujoco.mju_rotVecQuat(local_velocity, self.data.qvel[:3], inverse)
        self.records.append(np.r_[
            self.data.time, self.data.qpos[:3], local_velocity,
            self.data.ctrl, self.data.actuator_force,
        ])


def replay():
    """调用上游 argv 入口，按原脚本推进真实模型及锁定策略。"""
    viewers = []
    original_load = torch.jit.load

    def create_viewer(model, data):
        """接收上游构造的同一个 MjModel 和 MjData。"""
        viewer = HeadlessViewer(model, data)
        viewers.append(viewer)
        return viewer

    def load_on_cpu(file):
        """显式将作者发布的 TorchScript 权重映射至 CPU。"""
        return original_load(file, map_location="cpu")

    sys.path.insert(0, str(PROJECT))
    with (
        patch.object(sys, "argv", [str(SCRIPT), "g1.yaml"]),
        patch.object(mujoco.viewer, "launch_passive", create_viewer),
        patch.object(torch.jit, "load", load_on_cpu),
        torch.inference_mode(),
    ):
        states = runpy.run_path(str(SCRIPT), run_name="__main__")
    return np.stack(viewers[0].records), states


def summarize(trajectory, states):
    """以米、秒、机身速度和力矩量纲汇报实测轨迹。"""
    time = trajectory[:, 0]
    position = trajectory[:, 1:4]
    velocity = trajectory[:, 4:7]
    cmd = states["cmd"]
    return {
        "mujoco_version": mujoco.__version__,
        "physics_steps": int(states["counter"]),
        "sim_time_s": float(time[-1]),
        "physics_dt_s": float(states["simulation_dt"]),
        "policy_dt_s": float(states["simulation_dt"] * states["control_decimation"]),
        "policy_updates": int(states["counter"] // states["control_decimation"]),
        "obs_dim": int(states["num_obs"]),
        "action_dim": int(states["num_actions"]),
        "base_xyz_displacement_m": (position[-1] - position[0]).tolist(),
        "base_height_range_m": [float(position[:, 2].min()), float(position[:, 2].max())],
        "body_x_rms_tracking_error_m_s": float(np.sqrt(np.mean((velocity[:, 0] - cmd[0]) ** 2))),
        "peak_actuator_force_nm": float(np.abs(trajectory[:, -states["num_actions"]:]).max()),
    }


class Contracts(unittest.TestCase):
    """直接验证上游观测维度和关节扭矩函数的输入边界。"""

    def test_neutral_frame_and_pd(self):
        """单位姿态重力向下，零位置与速度差产生零力矩。"""
        sys.path.insert(0, str(PROJECT))
        definitions = runpy.run_path(str(SCRIPT))
        gravity = definitions["get_gravity_orientation"](np.array([1, 0, 0, 0]))
        np.testing.assert_allclose(gravity, [0, 0, -1])
        q = np.full(12, 0.2)
        np.testing.assert_allclose(definitions["pd_control"](q, q, q, q, q, q), 0)

    def test_policy_contract(self):
        """作者的 47 维输入得到 12 个有限动作，缺字段的批次被拒绝。"""
        policy = torch.jit.load(str(CHECKPOINT), map_location="cpu")
        with torch.inference_mode():
            observed = policy(torch.zeros(1, 47))
            self.assertEqual(tuple(observed.shape), (1, 12))
            self.assertTrue(torch.isfinite(observed).all())
            with self.assertRaisesRegex(torch.jit.Error, "Expected 47, got 46"):
                policy(torch.zeros(1, 46))


def main():
    """运行完整官方短回放并保存轨迹和固定维度断言。"""
    torch.set_num_threads(2)
    trajectory, states = replay()
    metrics = summarize(trajectory, states)
    assert trajectory.shape == (STEPS, 31)
    assert np.isfinite(trajectory).all() and np.all(np.diff(trajectory[:, 0]) > 0)
    assert metrics["obs_dim"] == 47 and metrics["action_dim"] == 12
    assert metrics["policy_updates"] == 100
    assert abs(metrics["sim_time_s"] - 2.0) < 1e-8
    output = Path(os.environ["EW_RUN_DIR"])
    np.save(output / "trajectory.npy", trajectory, allow_pickle=False)
    (output / "metrics.json").write_text(json.dumps(metrics, indent=2) + "\n")
    print(json.dumps(metrics))


if __name__ == "__main__":
    if sys.argv[1:] == ["--contract"]:
        unittest.main(argv=[sys.argv[0]], verbosity=2)
    else:
        main()
