"""使用标准库演示观察、动作、奖励和时间上限组成的环境协议。"""

from dataclasses import dataclass
import json
import math
import random


@dataclass(frozen=True)
class Transition:
    step_type: str
    observation: tuple[float, float]
    reward: float | None
    discount: float | None


class ToyBalance:
    """小角度线性模型，仅用于离线练习任务协议。"""

    def __init__(self, seed, max_steps=20):
        if type(max_steps) is not int or max_steps < 1:
            raise ValueError("步数上限须是正整数")
        self.random = random.Random(seed)
        self.max_steps = max_steps
        self.steps = max_steps
        self.angle_rad = 0.0
        self.velocity_rad_s = 0.0

    def reset(self):
        """从固定随机流取得起始角度，并开始一局。"""
        self.steps = 0
        self.angle_rad = self.random.uniform(-0.05, 0.05)
        self.velocity_rad_s = 0.0
        return Transition("FIRST", (self.angle_rad, self.velocity_rad_s), None, None)

    def step(self, action):
        """验证标量动作后推进 0.01 秒，返回新状态和奖励。"""
        if not isinstance(action, (int, float)) or not math.isfinite(action) or abs(action) > 1.0:
            raise ValueError("动作须是 [-1, 1] 内有限的标量")
        if self.steps == self.max_steps:
            return self.reset()

        dt = 0.01
        acceleration = 0.9 * self.angle_rad - 0.1 * self.velocity_rad_s + action
        self.velocity_rad_s += acceleration * dt
        self.angle_rad += self.velocity_rad_s * dt
        self.steps += 1
        reward = max(0.0, 1.0 - self.angle_rad**2 - 0.005 * action**2)
        kind = "LAST" if self.steps == self.max_steps else "MID"
        return Transition(kind, (self.angle_rad, self.velocity_rad_s), reward, 1.0)


if __name__ == "__main__":
    from dataclasses import asdict

    environment = ToyBalance(seed=42, max_steps=3)
    trace = [environment.reset(), *(environment.step(a) for a in (0.3, 0.1, -0.2))]
    print(json.dumps({"level": "L0", "steps": [asdict(item) for item in trace]}, indent=2))
