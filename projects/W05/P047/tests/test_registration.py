"""验证官方结果、刚体变换方向与输入缺失的行为。"""

import os
from pathlib import Path
import re
import unittest

import numpy as np
import open3d as o3d

RUN = Path(os.environ["EW_OFFICIAL_RUN"])


def cloud(points):
    """将 N×3 米制浮点坐标转换成实际 Open3D 点云。"""
    return o3d.geometry.PointCloud(o3d.utility.Vector3dVector(points))


class RegistrationTests(unittest.TestCase):
    """覆盖官方样例和小型可知真值的 CPU 夹具。"""

    def test_official_metrics(self):
        """对同批数据检查两种配准的有限变换和残差改善。"""
        self.assertEqual((RUN / "exit-code.txt").read_text().strip(), "0")
        output = (RUN / "stdout.log").read_text()
        scores = [(float(fitness), float(rmse)) for fitness, rmse in
                  re.findall(r"fitness=([0-9eE.+-]+), inlier_rmse=([0-9eE.+-]+)", output)]
        self.assertEqual(len(scores), 3)
        initial, *computed = scores
        for fitness, rmse in computed:
            self.assertGreater(fitness, initial[0])
            self.assertLessEqual(fitness, 1)
            self.assertGreaterEqual(rmse, 0)
            self.assertLess(rmse, initial[1])
        transforms = re.findall(r"Transformation is:\s*(\[\[.*?\]\])", output, re.S)
        self.assertEqual(len(transforms), 2)
        for text in transforms:
            numbers = re.sub(r"[\[\]]", "", text)
            matrix = np.fromstring(numbers, sep=" ").reshape(4, 4)
            self.assertTrue(np.isfinite(matrix).all())
            np.testing.assert_allclose(matrix[3], [0, 0, 0, 1])
            np.testing.assert_allclose(matrix[:3, :3].T @ matrix[:3, :3], np.eye(3), atol=0.005)
        print(f"initial, point-to-point, point-to-plane: {scores}")

    def test_known_translation(self):
        """使用非共面点断言 source 到 target 的已知变换方向。"""
        source = np.array([[0., 0., 0.], [0.7, 0., 0.], [0., 1.1, 0.],
                           [0., 0., 1.4], [1., 0.4, 0.9], [-0.3, -0.1, 0.5]])
        offset = np.array([0.04, -0.03, 0.02])
        result = o3d.pipelines.registration.registration_icp(
            cloud(source), cloud(source + offset), 0.12, np.eye(4),
            o3d.pipelines.registration.TransformationEstimationPointToPoint(),
        )
        self.assertAlmostEqual(result.fitness, 1.)
        self.assertLess(result.inlier_rmse, 1e-10)
        np.testing.assert_allclose(result.transformation[:3, 3], offset, atol=1e-10)

    def test_missing_cloud(self):
        """明确上游 I/O 的缺失语义是空点云。"""
        result = o3d.io.read_point_cloud(str(RUN / "missing.pcd"))
        self.assertTrue(result.is_empty())
