"""在 CPU 执行 GMR 官方 LAFAN1 到 Unitree G1 的单动作转换。"""

import json
import os
import runpy
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

import general_motion_retargeting as gmr
import mujoco
import numpy as np
from general_motion_retargeting.utils.lafan1 import load_bvh_file


ROOT = Path(os.environ["EW_ROOT"])
SRC = ROOT / "upstream/W17/P025"
BVH = ROOT / "assets/P025/walk/walk1_subject1.bvh"
SCRIPT = SRC / "scripts/bvh_to_robot.py"
MODEL_FILE = SRC / "assets/unitree_g1/g1_mocap_29dof.xml"


class HeadlessViewer:
    """接收官方输出的浮基位姿和关节数据，不启动图形窗口。"""

    def __init__(self, **_options):
        self.frames = []

    def step(self, root_pos, root_rot, dof_pos, **_options):
        """按统一帧序记下上游原始 IK 输出。"""
        self.frames.append(np.r_[root_pos, root_rot, dof_pos])

    def close(self):
        """提供上游正常结束时的查看器接口。"""


def execute():
    """调用上游命令行流程，对同一 BVH 保留 PKL 和 NumPy 轨迹。"""
    output = Path(os.environ["EW_RUN_DIR"])
    args = [
        str(SCRIPT), "--bvh_file", str(BVH), "--robot", "unitree_g1",
        "--format", "lafan1", "--save_path", str(output / "g1_walk.pkl"),
    ]
    with patch.object(gmr, "RobotMotionViewer", HeadlessViewer), patch.object(sys, "argv", args):
        state = runpy.run_path(str(SCRIPT), run_name="__main__")
    qpos = np.stack(state["robot_motion_viewer"].frames)
    np.save(output / "qpos.npy", qpos, allow_pickle=False)
    result = summarize(qpos, state["retargeter"].model)
    (output / "metrics.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result))


def summarize(qpos, model):
    """由浮基轨迹计算长度、移动路径和关节限位越界。"""
    assert qpos.ndim == 2 and qpos.shape[1] == model.nq == 36
    assert len(qpos) > 15 and np.isfinite(qpos).all()
    rotations = np.linalg.norm(qpos[:, 3:7], axis=1)
    np.testing.assert_allclose(rotations, 1.0, atol=1e-6, rtol=0)
    limits = model.jnt_range[model.jnt_limited != 0]
    controlled = qpos[:, model.jnt_qposadr[model.jnt_limited != 0]]
    excess = max(float(np.max(limits[:, 0] - controlled)),
                 float(np.max(controlled - limits[:, 1])), 0.0)
    return {
        "frames": len(qpos), "qpos_dim": model.nq, "joint_dim": model.nq - 7,
        "fps": 30, "root_path_length_m": float(np.linalg.norm(np.diff(qpos[:, :2], axis=0), axis=1).sum()),
        "base_height_range_m": [float(qpos[:, 2].min()), float(qpos[:, 2].max())],
        "largest_joint_limit_excess_rad": excess,
        "max_quat_normalization_error": float(np.max(np.abs(rotations - 1.0))),
    }


class Contracts(unittest.TestCase):
    """覆盖实际行走数据的数值边界和错误目标机器人。"""

    def test_sample_joint_limits(self):
        """实际行走前 32 帧要通过维度、四元数和位置上限。"""
        frames, height = load_bvh_file(str(BVH), format="lafan1")
        retargeter = gmr.GeneralMotionRetargeting("bvh_lafan1", "unitree_g1",
                                                 actual_human_height=height, verbose=False)
        qpos = np.stack([retargeter.retarget(frame) for frame in frames[:32]])
        result = summarize(qpos, retargeter.model)
        self.assertLessEqual(result["largest_joint_limit_excess_rad"], 1e-3)
        self.assertGreater(result["root_path_length_m"], 0.005)

    def test_unknown_robot(self):
        """无映射的目标机器人会被原接口拒绝。"""
        with self.assertRaises(KeyError):
            gmr.GeneralMotionRetargeting("bvh_lafan1", "missing_robot", verbose=False)


if __name__ == "__main__":
    if sys.argv[1:] == ["--contract"]:
        unittest.main(argv=[sys.argv[0]], verbosity=2)
    else:
        execute()
