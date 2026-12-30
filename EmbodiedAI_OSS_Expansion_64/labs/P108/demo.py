"""用可离线测试的动作契约校验虚拟操作回合。"""

import json
from math import isfinite


def check_action(action, lower, upper):
    """检查动作维数、有限性与区间，再返回可交给模拟器的数值。"""
    values = tuple(float(value) for value in action)
    if not len(values) == len(lower) == len(upper) or not values:
        raise ValueError("动作维数与环境规格不一致")
    for value, low, high in zip(values, lower, upper):
        if not all(isfinite(item) for item in (value, low, high)):
            raise ValueError("动作或边界存在非有限值")
        if not low <= value <= high:
            raise ValueError("动作超出环境允许范围")
    return values


def check_episode(samples):
    """回合中的仿真时间应递增，终止后不再写入新的步进记录。"""
    if not samples:
        raise ValueError("回合没有步进记录")
    previous_time = 0.0
    ended = False
    for step in samples:
        if ended:
            raise ValueError("回合终止后出现额外步进")
        if not isfinite(step["reward"]) or not previous_time < step["time_s"] < float("inf"):
            raise ValueError("奖励或仿真时钟无效")
        previous_time = step["time_s"]
        ended = step["done"]
    return len(samples)


if __name__ == "__main__":
    action = check_action((0.1, 0.0), (-1.0, -1.0), (1.0, 1.0))
    samples = [{"time_s": 0.05, "reward": 0.0, "done": False},
               {"time_s": 0.10, "reward": 0.0, "done": True}]
    print(json.dumps({"mode": "offline", "action": action, "valid_steps": check_episode(samples)}))
