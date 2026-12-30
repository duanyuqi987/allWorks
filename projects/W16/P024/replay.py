"""从官方动作数据回放 UnitreeH1 的 CPU 轨迹并验证重复性。"""

import json
import os
import sys
import unittest
from pathlib import Path

import jax
import loco_mujoco
import mujoco
import numpy as np
import yaml
from loco_mujoco.datasets.data_generation.utils import ExtendTrajData
from loco_mujoco.task_factories import DefaultDatasetConf, ImitationFactory


ASSETS = Path(os.environ["EW_ROOT"]) / "assets/P024"
STEPS = 64


def bind_dataset_cache():
    """把官方默认数据入口指向已固定版本的工作区目录。"""
    filename = Path(loco_mujoco.PATH_TO_VARIABLES)
    config = yaml.safe_load(filename.read_text()) or {}
    config["LOCOMUJOCO_MODELS_PATH"] = str(ASSETS / "models")
    config["LOCOMUJOCO_CONVERTED_DEFAULT_PATH"] = str(ASSETS / "default")
    filename.write_text(yaml.safe_dump(config))


def create_env():
    """使用官方 README 中 UnitreeH1 的 squat 数据项构造环境。"""
    return ImitationFactory.make(
        "UnitreeH1", default_dataset_conf=DefaultDatasetConf(["squat"]), n_substeps=20,
    )


def rollout(env):
    """用上游回放记录器采集 64 个参考运动样本的关节状态。"""
    np.random.seed(42)
    record = ExtendTrajData(env, STEPS, env._model)
    env.play_trajectory(
        n_episodes=1, n_steps_per_episode=STEPS, render=False, record=False,
        callback_class=record, quiet=True, key=jax.random.key(42),
    )
    frames = record.recorder["qpos"]
    assert record.current_length == STEPS
    assert np.isfinite(frames).all() and frames.shape[1] == env._model.nq
    assert np.any(np.abs(frames[1:] - frames[:-1]) > 1e-7)
    return frames


class Contracts(unittest.TestCase):
    """校验可重复的运动回放及非法数据类型的早期拒绝。"""

    def test_repeatable_replay(self):
        """相同环境和固定种子给出相同逐帧参考姿态。"""
        env, _ = create_env()
        self.assertEqual(env._model.nu, 19)
        np.testing.assert_array_equal(rollout(env), rollout(env))

    def test_wrong_dataset_type(self):
        """不存在的官方轨迹集合类型会在加载前报错。"""
        with self.assertRaisesRegex(ValueError, "Only 'mocap'"):
            DefaultDatasetConf(task="squat", dataset_type="wrong")


def main():
    """保存源轨迹长度、回放频率和实际关节/基座量。"""
    env, trajectory = create_env()
    poses = rollout(env)
    data = {
        "mujoco_version": mujoco.__version__, "jax_version": jax.__version__,
        "backend": jax.default_backend(), "actuators": env._model.nu,
        "qpos_dim": env._model.nq,
        "asset_frames": int(trajectory.data.split_points[trajectory.data.n_trajectories]),
        "padded_frames": int(trajectory.data.qpos.shape[0]),
        "recorded_frames": STEPS, "control_dt_s": float(env.dt),
        "base_height_range_m": [float(poses[:, 2].min()), float(poses[:, 2].max())],
        "largest_joint_motion_rad": float(np.ptp(poses[:, 7:], axis=0).max()),
    }
    output = Path(os.environ["EW_RUN_DIR"])
    np.save(output / "qpos.npy", poses, allow_pickle=False)
    (output / "metrics.json").write_text(json.dumps(data, indent=2) + "\n")
    print(json.dumps(data))


if __name__ == "__main__":
    bind_dataset_cache()
    if sys.argv[1:] == ["--contract"]:
        unittest.main(argv=[sys.argv[0]], verbosity=2)
    else:
        main()
