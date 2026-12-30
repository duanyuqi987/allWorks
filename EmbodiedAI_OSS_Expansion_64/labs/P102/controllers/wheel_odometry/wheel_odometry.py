"""通过真实 Webots 控制器 API 获取编码器，并用 Supervisor 位姿计算误差。"""

import csv
import json
from math import atan2, dist, sqrt
from random import Random
import traceback

from controller import Supervisor
from demo import Pose2D, WheelGeometry, integrate_wheel_step, perturb_wheel_step


WHEELS = WheelGeometry(0.032, 0.136)
SEED = 102
SIGMA_RAD = 0.015


class SimulatedDrive:
    """在同一个 Webots 控制周期对齐车体位姿与两个编码器。"""

    def __init__(self, robot):
        self.robot = robot
        self.step_ms = int(robot.getBasicTimeStep())
        self.body = robot.getSelf()
        self.motors = [robot.getDevice(f"{name} motor") for name in ("left", "right")]
        self.encoders = [robot.getDevice(f"{name} encoder") for name in ("left", "right")]
        for motor in self.motors:
            motor.setPosition(float("inf"))
            motor.setVelocity(0.0)
        for encoder in self.encoders:
            encoder.enable(self.step_ms)
        self.rng = Random(SEED)
        self.clean = self.noisy = Pose2D()
        self.step()
        self.previous = self.read_encoders()
        self.origin = self.read_pose()

    def step(self):
        """推进一个同步仿真周期，窗口关闭时终止验证。"""
        if self.robot.step(self.step_ms) == -1:
            raise RuntimeError("Webots 在实验完成前退出")

    def read_encoders(self):
        """返回左右轮的累计角度，单位为弧度。"""
        return tuple(encoder.getValue() for encoder in self.encoders)

    def read_pose(self):
        """从 Supervisor 读取世界系平面位姿。"""
        x, y, _ = self.body.getPosition()
        rotation = self.body.getOrientation()
        return Pose2D(x, y, atan2(rotation[3], rotation[0]))

    def record_step(self):
        """基于同一组真实编码器增量更新干净与加噪里程计。"""
        self.step()
        current = self.read_encoders()
        left, right = (value - previous for value, previous in zip(current, self.previous))
        self.previous = current
        self.clean = integrate_wheel_step(self.clean, WHEELS, left, right)
        noisy_step = perturb_wheel_step(left, right, self.rng, SIGMA_RAD)
        self.noisy = integrate_wheel_step(self.noisy, WHEELS, *noisy_step)
        pose = self.read_pose()
        truth = Pose2D(pose.x_m - self.origin.x_m, pose.y_m - self.origin.y_m, pose.heading_rad - self.origin.heading_rad)
        return self.robot.getTime(), current, truth, self.clean, self.noisy

    def drive_for(self, left, right, steps):
        """让模拟车按固定的轮速指令运行指定步数。"""
        for motor, velocity in zip(self.motors, (left, right)):
            motor.setVelocity(velocity)
        return [self.record_step() for _ in range(steps)]


def xy(pose):
    """返回平面坐标用于距离和误差统计。"""
    return pose.x_m, pose.y_m


def record_trace(samples):
    """写出按模拟时间排列的编码器、参考位姿和两种里程计。"""
    with open("/out/odometry.csv", "w", newline="") as output:
        writer = csv.writer(output)
        writer.writerow(("time_s", "left_encoder_rad", "right_encoder_rad", "truth_x_m", "truth_y_m",
                         "truth_heading_rad", "clean_x_m", "clean_y_m", "clean_heading_rad",
                         "noisy_x_m", "noisy_y_m", "noisy_heading_rad"))
        for time, angles, truth, clean, noisy in samples:
            writer.writerow((time, *angles, *xy(truth), truth.heading_rad,
                             *xy(clean), clean.heading_rad, *xy(noisy), noisy.heading_rad))


def verify_trace(samples):
    """验证模拟车完成直行与转弯，干净里程计接近仿真参考。"""
    initial, final = samples[0], samples[-1]
    clean_rmse = sqrt(sum(dist(xy(truth), xy(clean)) ** 2 for _, _, truth, clean, _ in samples) / len(samples))
    noisy_rmse = sqrt(sum(dist(xy(truth), xy(noisy)) ** 2 for _, _, truth, _, noisy in samples) / len(samples))
    displacement = dist(xy(initial[2]), xy(final[2]))
    noise_shift = dist(xy(final[3]), xy(final[4]))
    assert all(left[0] < right[0] for left, right in zip(samples, samples[1:]))
    assert displacement > 0.25 and abs(final[2].heading_rad) > 0.5
    assert clean_rmse < 0.08 and 0.0 < noise_shift < 0.25
    return {"samples": len(samples), "simulation_seconds": final[0], "truth_displacement_m": displacement,
            "truth_heading_rad": final[2].heading_rad, "clean_rmse_m": clean_rmse, "noisy_rmse_m": noisy_rmse,
            "terminal_noise_shift_m": noise_shift, "noise_seed": SEED, "noise_sigma_rad": SIGMA_RAD}


def main():
    """运行直行、转弯和停车三段虚拟场景，再向 Webots 返回检验结果。"""
    robot = Supervisor()
    try:
        drive = SimulatedDrive(robot)
        samples = drive.drive_for(3.5, 3.5, 100)
        samples += drive.drive_for(1.5, 4.0, 70)
        samples += drive.drive_for(0.0, 0.0, 20)
        record_trace(samples)
        metrics = verify_trace(samples)
        with open("/out/metrics.json", "w") as output:
            json.dump(metrics, output)
        print(json.dumps(metrics), flush=True)
    except Exception:
        traceback.print_exc()
        robot.simulationQuit(1)
    else:
        robot.simulationQuit(0)


if __name__ == "__main__":
    main()
