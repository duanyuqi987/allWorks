"""按官方 Menagerie MJCF 在 MuJoCo CPU 中编译并推进 G1。"""

import json
import os
from pathlib import Path
import unittest

import mujoco
import numpy as np


class MenagerieSceneTests(unittest.TestCase):
    """校验模型数据、步长和缺失网格的错误路径。"""

    def test_load_and_step(self):
        """编译官方 G1 场景并以官方 stand keyframe 作为初始状态。"""
        root = Path(os.environ["EW_ROOT"])
        scene = root / "upstream/W13/P019/unitree_g1/scene.xml"
        model = mujoco.MjModel.from_xml_path(str(scene))
        data = mujoco.MjData(model)
        key = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_KEY, "stand")
        self.assertGreaterEqual(key, 0)
        self.assertGreater(model.nmesh, 0)
        self.assertEqual(data.ctrl.shape, (model.nu,))
        self.assertEqual(model.nu, model.njnt - 1)
        mujoco.mj_resetDataKeyframe(model, data, key)
        for _ in range(100):
            mujoco.mj_step(model, data)
        self.assertAlmostEqual(data.time, model.opt.timestep * 100)
        for state in (data.qpos, data.qvel, data.ctrl):
            self.assertTrue(np.isfinite(state).all())
        result = dict(njnt=model.njnt, nq=model.nq, nv=model.nv, nu=model.nu,
                      mesh_count=model.nmesh, physics_step_s=float(model.opt.timestep),
                      elapsed_s=float(data.time), frames=100, mujoco=mujoco.__version__)
        (Path(os.environ["EW_RUN_DIR"]) / "metrics.json").write_text(json.dumps(result) + "\n")
        print(json.dumps(result))

    def test_missing_mesh(self):
        """缺失带文件引用的网格应使 MJCF 编译报错。"""
        scene = ('<mujoco><asset><mesh name="not_present" file="missing-mesh.stl"/>'
                 '</asset><worldbody><geom type="mesh" mesh="not_present"/></worldbody></mujoco>')
        with self.assertRaisesRegex(ValueError, "missing-mesh.stl"):
            mujoco.MjModel.from_xml_string(scene)


if __name__ == "__main__":
    unittest.main(verbosity=2)
