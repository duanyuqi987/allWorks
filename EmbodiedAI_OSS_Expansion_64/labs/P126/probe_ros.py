"""采集原版 CHAMP ROS 1 节点的 12 关节指令和四足步态相位。"""

from collections import deque
import json
import math
from pathlib import Path
from threading import Lock
from time import monotonic, sleep

from champ_msgs.msg import ContactsStamped
from geometry_msgs.msg import Twist
import rospy
from sensor_msgs.msg import JointState
import yaml

NAMESPACE = "/champ_acceptance"
LEGS = ("left_front", "right_front", "left_hind", "right_hind")


class Recording:
    """在 ROS 回调与阶段检验之间保存同一时间轴的观测。"""

    def __init__(self):
        self.lock = Lock()
        self.joints = deque(maxlen=2000)
        self.contacts = deque(maxlen=2000)

    def record(self, samples, message):
        """记录回环接收时刻及原版消息。"""
        with self.lock:
            samples.append((monotonic(), message))

    def after(self, since):
        """导出指定接受窗口中的关节状态及相位标志。"""
        with self.lock:
            joints = [message for at, message in self.joints if at >= since]
            contacts = [tuple(message.contacts) for at, message in self.contacts if at >= since]
        return joints, contacts


def drive(command, recording, forward, duration):
    """在有界窗口内向原版节点的平滑输入话题发送合成速度。"""
    message = Twist()
    message.linear.x = forward
    started = monotonic()
    while monotonic() - started < duration:
        command.publish(message)
        sleep(0.03)
    return recording.after(started + 0.18)


def expected_joint_order():
    """读取原版机器人关节映射，依次返回四腿的 12 个运动关节。"""
    path = Path("/ws/src/champ_ros/champ_config/config/joints/joints.yaml")
    mapping = yaml.safe_load(path.read_text())
    return [joint for leg in LEGS for joint in mapping[leg][:3]]


def validate_joint_messages(messages, expected):
    """核对关节名、数值和 ROS 出帧时间。"""
    assert len(messages) >= 15, f"关节状态仅 {len(messages)} 条"
    assert all(list(sample.name) == expected and len(sample.position) == 12 for sample in messages)
    assert all(math.isfinite(value) for sample in messages for value in sample.position)
    assert all(a.header.stamp < b.header.stamp for a, b in zip(messages, messages[1:]))
    return [tuple(sample.position) for sample in messages]


def verify_samples(idle, moving, recovery):
    """对照静止、步态和归零三个窗口，检查对角步态及回零。"""
    names = expected_joint_order()
    resting = validate_joint_messages(idle[0], names)
    walking = validate_joint_messages(moving[0], names)
    stopped = validate_joint_messages(recovery[0], names)
    neutral = resting[-1]
    excursion = max(abs(value - zero) for row in walking for value, zero in zip(row, neutral))
    residual = max(abs(value - zero) for value, zero in zip(stopped[-1], neutral))
    phases = set(moving[1])
    assert (True, False, False, True) in phases and (False, True, True, False) in phases, phases
    assert excursion > 0.02 and residual < 1e-5, (excursion, residual)
    actuator_topic = f"{NAMESPACE}/joint_group_position_controller/command"
    assert actuator_topic not in dict(rospy.get_published_topics())
    return {"forward_m_s": 0.16, "joints": names, "samples_idle": len(resting),
            "samples_moving": len(walking), "samples_stopped": len(stopped),
            "phase_patterns": sorted(phases), "max_joint_motion_rad": excursion,
            "max_stop_residual_rad": residual}


def main():
    """运行原版节点的 CPU 行走指令用例，并输出机读指标。"""
    rospy.init_node("champ_cpu_probe", anonymous=True)
    recording = Recording()
    joints = rospy.Subscriber(f"{NAMESPACE}/joint_states", JointState,
                              lambda msg: recording.record(recording.joints, msg), queue_size=100)
    contacts = rospy.Subscriber(f"{NAMESPACE}/foot_contacts", ContactsStamped,
                                 lambda msg: recording.record(recording.contacts, msg), queue_size=100)
    command = rospy.Publisher(f"{NAMESPACE}/cmd_vel/smooth", Twist, queue_size=1)
    rospy.wait_for_message(f"{NAMESPACE}/joint_states", JointState, timeout=6)
    idle = drive(command, recording, 0.0, 0.6)
    walking = drive(command, recording, 0.16, 1.6)
    recovered = drive(command, recording, 0.0, 0.8)
    result = json.dumps(verify_samples(idle, walking, recovered), indent=2, allow_nan=False)
    Path("/evidence/metrics.json").write_text(result + "\n", encoding="utf-8")
    print(result)
    joints.unregister()
    contacts.unregister()


if __name__ == "__main__":
    main()
