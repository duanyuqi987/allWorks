"""用已知相机外参验证 SE(3)、投影和带边界的最小二乘。"""

import math
import unittest

import numpy as np


def inverse_transform(transform):
    """对米制刚体变换作解析逆，输出相反方向的 4×4 变换。"""
    result = np.eye(4)
    result[:3, :3] = transform[:3, :3].T
    result[:3, 3] = -result[:3, :3] @ transform[:3, 3]
    return result


def project(camera_points, focal, center):
    """把相机前方的 N×3 米制坐标转成 N×2 像素。"""
    if np.any(camera_points[:, 2] <= 0):
        raise ValueError("camera depth must be positive")
    return camera_points[:, :2] / camera_points[:, 2, None] * focal + center


def fit_intrinsics(points, pixels):
    """用已知相机坐标拟合两轴焦距和主点，拒绝秩亏输入。"""
    normalized = project(points, 1, 0)
    estimates = []
    for axis in range(2):
        design = np.column_stack((normalized[:, axis], np.ones(len(points))))
        params, _, rank, _ = np.linalg.lstsq(design, pixels[:, axis], rcond=None)
        if rank != 2:
            raise ValueError("rank-deficient calibration input")
        estimates.append(params)
    return np.array(estimates)


class GeometryTests(unittest.TestCase):
    """分别检验坐标方向、非零外参、拟合与退化输入。"""

    def test_transform_and_projection(self):
        """检查三维非同轴旋转的往返和留出点重投影。"""
        angle = math.pi / 6
        c, s = math.cos(angle), math.sin(angle)
        pose = np.array([[c, 0., s, 0.3], [0., 1., 0., -0.1],
                         [-s, 0., c, 1.1], [0., 0., 0., 1.]])
        points = np.array([[0., 0., 0., 1.], [0.5, 0.2, 0., 1.],
                           [0.1, -0.3, 0.5, 1.], [-0.1, 0.1, 0.4, 1.],
                           [0.2, 0.3, 0.1, 1.]])
        camera = (pose @ points.T).T
        np.testing.assert_allclose(inverse_transform(np.eye(4)), np.eye(4))
        restored = (inverse_transform(pose) @ camera.T).T
        np.testing.assert_allclose(restored, points, atol=1e-12)
        np.testing.assert_allclose(camera[0, :3], [0.3, -0.1, 1.1], atol=1e-12)
        pixels = project(camera[:, :3], np.array([500., 520.]), np.array([320., 240.]))
        calibration = fit_intrinsics(camera[:-1, :3], pixels[:-1])
        np.testing.assert_allclose(calibration, [[500, 320], [520, 240]], atol=1e-10)
        holdout = project(camera[-1:, :3], calibration[:, 0], calibration[:, 1])
        np.testing.assert_allclose(holdout, pixels[-1:], atol=1e-10)
        print(f"se3_roundtrip_m={np.abs(restored-points).max():.3g}, "
              f"holdout_pixel_error={np.abs(holdout-pixels[-1:]).max():.3g}")

    def test_degenerate_input(self):
        """负深度与缺少两轴覆盖的标定均须拒绝。"""
        with self.assertRaisesRegex(ValueError, "positive"):
            project(np.array([[0., 0., -1.]]), 1, 0)
        with self.assertRaisesRegex(ValueError, "rank-deficient"):
            fit_intrinsics(np.array([[0., 0., 1.], [0., 0., 2.]]), np.zeros((2, 2)))


if __name__ == "__main__":
    unittest.main(verbosity=2)
