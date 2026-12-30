"""让 ASAP 官方 ONNX 步态经隔离 DDS 驱动原 MuJoCo 仿真。"""

import json
import os
import socket
import sys
import time
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

import mujoco
import mujoco.viewer
import numpy as np
import onnxruntime
import rclpy
import yaml
from rclpy.clock import ClockType
from rclpy.parameter import Parameter
from rclpy.time import Time
from unitree_sdk2py.core.channel import ChannelFactoryInitialize


ROOT = Path(os.environ["EW_ROOT"])
REPO = ROOT / "upstream/W18/P027"
PROJECT = REPO / "sim2real"
LOCOMOTION = next((PROJECT / "models/dec_loco").glob("*/model_6600.onnx"))

sys.path[:0] = [str(REPO), str(PROJECT), str(PROJECT / "rl_policy")]
from base_policy import BasePolicy
from deepmimic_dec_loco_height import MotionTrackingDecLocoHeightPolicy
from sim2real.sim_env.base_sim import BaseSimulator


def load_config():
    """使用官方 G1 配置，指定仅回环的实验域和无图形入口。"""
    config = yaml.safe_load((PROJECT / "config/g1_29dof_hist.yaml").read_text())
    config.update(
        DOMAIN_ID=81, INTERFACE="lo", USE_JOYSTICK=False, PRINT_SCENE_INFORMATION=False,
        ROBOT_SCENE=str((PROJECT / config["ROBOT_SCENE"]).resolve()),
    )
    return config


def wait_next(read, previous, name):
    """等待 DDS 接收器取得新的消息对象，有界退出。"""
    timeout = time.monotonic() + 0.8
    while time.monotonic() < timeout:
        current = read()
        if current is not None and current is not previous:
            return current
        time.sleep(0.001)
    raise RuntimeError(f"no new {name} message on simulated DDS")


def build(node, config):
    """创建原模型和策略，预览由主进程以固定步数调度。"""
    constructor = onnxruntime.InferenceSession

    def cpu_session(path):
        """实际 ONNX Runtime 会话固定 CPU，限制并发线程。"""
        options = onnxruntime.SessionOptions()
        options.intra_op_num_threads = 2
        options.inter_op_num_threads = 1
        return constructor(path, sess_options=options, providers=["CPUExecutionProvider"])

    def no_viewer(*_args, **_kwargs):
        """官方仿真器只用于固定步数调用 sim_step。"""
        return SimpleNamespace()

    def no_keys(_policy):
        """短回放由实验程序调用官方键盘处理函数。"""

    with (
        patch.object(mujoco.viewer, "launch_passive", no_viewer),
        patch.object(BasePolicy, "start_key_listener", no_keys),
        patch.object(onnxruntime, "InferenceSession", cpu_session),
    ):
        simulator = BaseSimulator(config, node)
        controller = MotionTrackingDecLocoHeightPolicy(
            config, node, str(LOCOMOTION), str(PROJECT / "models/mimic"), use_jit=False,
        )
    simulator.mj_data.qpos[7:] = simulator.robot.DEFAULT_DOF_ANGLES
    simulator.elastic_band.enable = False
    mujoco.mj_forward(simulator.mj_model, simulator.mj_data)
    return simulator, controller


def verify_no_state(simulator, controller):
    """在无首帧反馈时，策略应保持不发送。"""
    initial = simulator.unitree_bridge.low_cmd
    assert controller.state_processor.robot_low_state is None
    controller.rl_inference()
    time.sleep(0.05)
    assert simulator.unitree_bridge.low_cmd is initial


def simulate(simulator, controller, steps):
    """以官方 5 ms 物理和 20 ms 策略节拍推进闭环。"""
    simulator_bridge = simulator.unitree_bridge
    subscriber = controller.state_processor
    controller.handle_keyboard_button("]")
    controller.stand_command[0, 0] = 1
    controller.lin_vel_command[0, 0] = 0.15
    last_state = None
    states, commands = [], []
    for step in range(steps):
        simulator.sim_step()
        if step % 4 == 0:
            controller.node.get_clock().set_ros_time_override(
                Time(seconds=simulator.mj_data.time, clock_type=ClockType.ROS_TIME)
            )
            last_state = wait_next(lambda: subscriber.robot_low_state, last_state, "LowState")
            last_cmd = simulator_bridge.low_cmd
            controller.rl_inference()
            msg = wait_next(lambda: simulator_bridge.low_cmd, last_cmd, "LowCmd")
            commands.append([motor.q for motor in msg.motor_cmd[:29]])
        fields = simulator.mj_data
        states.append(np.r_[fields.time, fields.qpos[:3], fields.qvel[:3], fields.ctrl])
    return np.stack(states), np.stack(commands)


def save_result(simulator, controller, states, commands):
    """保存实际仿真状态和 DDS 指令数值。"""
    actions = controller.onnx_policy_session.get_outputs()[0]
    assert commands.shape == (len(states) // 4, 29)
    assert states.shape[1] == 36 and np.isfinite(states).all() and np.isfinite(commands).all()
    assert float(np.abs(states[:, -29:]).max()) <= float(simulator.unitree_bridge.torque_limit.max())
    result = {
        "backend": controller.onnx_policy_session.get_providers(),
        "physics_steps": len(states), "sim_time_s": float(states[-1, 0]),
        "physics_dt_s": simulator.sim_dt, "policy_dt_s": simulator.sim_dt * 4,
        "dds_state_and_command_updates": len(commands), "dds_interface": "lo", "dds_domain": 81,
        "policy_clock": "ROS simulation time",
        "pre_feedback_command_suppressed": True,
        "policy_input_shape": controller.onnx_policy_session.get_inputs()[0].shape,
        "policy_output_shape": actions.shape, "joint_commands": 29,
        "base_xyz_displacement_m": (states[-1, 1:4] - states[0, 1:4]).tolist(),
        "base_height_range_m": [float(states[:, 3].min()), float(states[:, 3].max())],
        "peak_torque_nm": float(np.abs(states[:, -29:]).max()),
    }
    output = Path(os.environ["EW_RUN_DIR"])
    np.savez(output / "trajectory.npz", states=states, commands=commands)
    (output / "metrics.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result))


def main():
    """仅在确认命名空间只有回环时建立控制链。"""
    assert tuple(name for _, name in socket.if_nameindex()) == ("lo",)
    config = load_config()
    ChannelFactoryInitialize(config["DOMAIN_ID"], "lo")
    rclpy.init()
    node = rclpy.create_node(
        "asap_sim2sim_course", parameter_overrides=[Parameter("use_sim_time", value=True)],
    )
    try:
        simulator, controller = build(node, config)
        verify_no_state(simulator, controller)
        steps = 40 if sys.argv[1:] == ["--contract"] else 400
        states, commands = simulate(simulator, controller, steps)
        save_result(simulator, controller, states, commands)
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == "__main__":
    main()
