"""核对官方 CHAMP URDF 的四腿拓扑和运动关节。"""

from math import isfinite
from pathlib import Path
import unittest
from xml.etree import ElementTree

MODEL = Path("/ws/src/champ_ros/champ_description/urdf/champ.urdf")
LEGS = ("lf", "rf", "lh", "rh")


def leg_actuators(robot, leg):
    """读取单腿四段关节链，返回三个连续运动关节的名称。"""
    names = [f"{leg}_{prefix}_joint" for prefix in ("hip", "upper_leg", "lower_leg", "foot")]
    joints = [robot.find(f"./joint[@name='{name}']") for name in names]
    if any(joint is None for joint in joints):
        raise ValueError("单腿的关节路径不完整")
    if joints[-1].get("type") != "fixed":
        raise ValueError("足端末端应是固定关节")
    for upstream, downstream in zip(joints, joints[1:]):
        if upstream.find("child").get("link") != downstream.find("parent").get("link"):
            raise ValueError("单腿关节链不连续")
    for joint in joints[:3]:
        axis = [float(value) for value in joint.find("axis").get("xyz").split()]
        if len(axis) != 3 or not all(isfinite(value) for value in axis) or sum(x * x for x in axis) != 1:
            raise ValueError("运动轴必须是三维有限单位向量")
        if joint.get("type") not in ("revolute", "continuous"):
            raise ValueError("前三个关节应为旋转关节")
    return names[:3]


class ModelTests(unittest.TestCase):
    def setUp(self):
        self.robot = ElementTree.parse(MODEL).getroot()

    def test_official_four_leg_model(self):
        actuators = [name for leg in LEGS for name in leg_actuators(self.robot, leg)]
        self.assertEqual(len(set(actuators)), 12)

    def test_missing_foot_segment(self):
        self.robot.remove(self.robot.find("./joint[@name='lf_foot_joint']"))
        with self.assertRaisesRegex(ValueError, "路径"):
            leg_actuators(self.robot, "lf")

    def test_incorrect_parent_link(self):
        self.robot.find("./joint[@name='lf_upper_leg_joint']/parent").set("link", "base_link")
        with self.assertRaisesRegex(ValueError, "不连续"):
            leg_actuators(self.robot, "lf")

    def test_nonfinite_axis(self):
        self.robot.find("./joint[@name='lf_hip_joint']/axis").set("xyz", "nan 0 0")
        with self.assertRaisesRegex(ValueError, "有限"):
            leg_actuators(self.robot, "lf")


if __name__ == "__main__":
    unittest.main()
