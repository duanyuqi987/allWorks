"""用小型 MJCF 检验电机传感器对齐约束和异常输入。"""

import unittest

import mujoco

from scene_smoke import motor_joint_ids


def build_model(sensors):
    """创建共享一个执行器的两个仿真关节，便于构造错误映射。"""
    return mujoco.MjModel.from_xml_string(f"""
        <mujoco><worldbody>
          <body pos="0 0 1"><joint name="active"/><geom size=".1"/></body>
          <body pos="1 0 1"><joint name="other"/><geom size=".1"/></body>
        </worldbody><actuator><motor joint="active"/></actuator>
        <sensor>{sensors}</sensor></mujoco>
    """)


class MotorSensorLayoutTests(unittest.TestCase):
    POS = '<jointpos joint="active"/>'
    VEL = '<jointvel joint="active"/>'
    TORQUE = '<jointactuatorfrc joint="active"/>'

    def test_expected_layout(self):
        self.assertEqual(motor_joint_ids(build_model(self.POS + self.VEL + self.TORQUE)).tolist(), [0])

    def test_missing_torque_sensor(self):
        with self.assertRaises(AssertionError):
            motor_joint_ids(build_model(self.POS + self.VEL))

    def test_reordered_sensors(self):
        with self.assertRaises(AssertionError):
            motor_joint_ids(build_model(self.VEL + self.POS + self.TORQUE))

    def test_position_sensor_for_another_joint(self):
        with self.assertRaises(AssertionError):
            motor_joint_ids(build_model('<jointpos joint="other"/>' + self.VEL + self.TORQUE))


if __name__ == "__main__":
    unittest.main()
