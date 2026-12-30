"""运行 HOVER 上游无窗口 PD 例程并记录仿真状态。"""

import hashlib
import json
import os
import runpy
import sys
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

import joblib
import numpy as np
import torch

from neural_wbc import data


ROOT = Path(os.environ["EW_ROOT"])
RUN = Path(os.environ["EW_RUN_DIR"])
SOURCE = ROOT / "upstream/W19/P029/neural_wbc/inference_env/scripts/mujoco_viewer_player.py"
STEPS = 20


def neutral_motion(path):
    """写入 50 Hz 静止参考，通过上游 H1 模型推导关节数量。"""
    tree = ET.parse(data.get_data_path("motion_lib/h1.xml"))
    count = len(tree.findall(".//worldbody//body")) + 3
    offsets = np.zeros((100, 3), dtype=np.float32)
    offsets[:, 2] = 1.0
    pose = np.zeros((100, count, 3), dtype=np.float32)
    joblib.dump({"neutral": {"fps": 50, "pose_aa": pose, "root_trans_offset": offsets}}, path)


def load_demo():
    """仅将缺失的参考路径指向中立测试数据，其余模型使用上游原件。"""
    fixture = RUN / "neutral-reference.pkl"
    neutral_motion(fixture)
    original = data.get_data_path

    def local_asset(relative):
        return str(fixture) if relative == "motions/stable_punch.pkl" else original(relative)

    data.get_data_path = local_asset
    sys.argv = [str(SOURCE), "--headless", "--max_iterations", str(STEPS)]
    return runpy.run_path(str(SOURCE))


def measured_player(player, records):
    """记录原始播放器每次逻辑步更新后的姿态和电机控制量。"""
    class MeasuredPlayer(player):
        def play_once(self, ext_actions=None):
            result = super().play_once(ext_actions)
            sim = self.env.robot._sim
            records.append((sim.data.time, sim.data.qpos.copy(), sim.data.ctrl.copy(), int(result[2].sum())))
            return result

    return MeasuredPlayer


def run_demo():
    """按官方 demo_mode 和内置关节指令运行原始 main。"""
    torch.manual_seed(42)
    np.random.seed(42)
    module = load_demo()
    steps = []
    namespace = module["main"].__globals__
    namespace["DeploymentPlayer"] = measured_player(namespace["DeploymentPlayer"], steps)
    module["main"]()
    return steps


def main():
    """保存参考摘要、真实物理时间和可核验轨迹。"""
    steps = run_demo()
    times, positions, controls, dones = (np.asarray(field) for field in zip(*steps))
    assert positions.shape == (STEPS, 26) and controls.shape == (STEPS, 19)
    assert np.isfinite(positions).all() and np.isfinite(controls).all()
    np.testing.assert_allclose(np.diff(times), 0.02, rtol=1e-9)
    assert np.ptp(positions[:, 7:], axis=0).max() > 1e-5
    np.save(RUN / "qpos.npy", positions, allow_pickle=False)
    metrics = {
        "control_steps": len(times), "physical_steps": len(times) * 4, "simulated_s": times[-1],
        "actuators": controls.shape[1], "base_height_range_m": [float(positions[:, 2].min()), float(positions[:, 2].max())],
        "max_abs_control": float(np.max(np.abs(controls))), "termination_flags": int(dones.sum()),
        "reference_sha256": hashlib.sha256((RUN / "neutral-reference.pkl").read_bytes()).hexdigest(),
    }
    (RUN / "metrics.json").write_text(json.dumps(metrics, indent=2) + "\n")
    print(json.dumps(metrics))


class Contracts(unittest.TestCase):
    """为 H1 物理过步检查 19 通道边界和无效控制输入。"""

    def test_wrong_action_shape_halts_before_simulation(self):
        """拒绝少一个关节的指令并保留仿真时刻。"""
        from mujoco_wrapper.mujoco_simulator import WBCMujoco

        sim = WBCMujoco(data.get_data_path("mujoco/models/scene.xml"), device=torch.device("cpu"))
        with self.assertRaisesRegex(ValueError, "does not match number of actuators"):
            sim.step(np.zeros((1, 18)))
        self.assertEqual(sim.data.time, 0.0)

    def test_step_age_and_finite_state(self):
        """名义 19 通道输入推进 4 个物理周期并返回有限状态。"""
        from mujoco_wrapper.mujoco_simulator import WBCMujoco

        sim = WBCMujoco(data.get_data_path("mujoco/models/scene.xml"), device=torch.device("cpu"))
        sim.step(np.zeros((1, 19)), nsteps=4)
        self.assertAlmostEqual(sim.data.time, 0.02)
        self.assertTrue(np.isfinite(sim.data.qpos).all())


if __name__ == "__main__":
    if "--contract" in sys.argv:
        unittest.main(argv=[sys.argv[0]], verbosity=2)
    else:
        main()
