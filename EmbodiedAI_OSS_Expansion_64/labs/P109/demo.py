"""用固定的布局、风格与语言指令对齐两个厨房回合。"""

from dataclasses import asdict, dataclass
import json


@dataclass(frozen=True)
class SceneKey:
    """用于复跑比较的厨房场景和任务字段，不包含模型资产。"""

    layout_id: int
    style_id: int
    seed: int
    instruction: str

    def __post_init__(self):
        """拒绝本课程固定场景模式的随机哨兵和空语言指令。"""
        if any(type(value) is not int or value < 0 for value in (self.layout_id, self.style_id, self.seed)):
            raise ValueError("场景 ID 和种子必须为非负整数")
        if not isinstance(self.instruction, str) or not self.instruction.strip():
            raise ValueError("缺少任务语言指令")


def compare_scene(before, after):
    """仅允许布局、风格、种子和指令一致的回合进入同条件对照。"""
    if before != after:
        raise ValueError("两轮厨房任务的场景或指令不一致")


if __name__ == "__main__":
    key = SceneKey(0, 0, 109, "open the top drawer")
    compare_scene(key, key)
    print(json.dumps({"mode": "offline", "scene": asdict(key), "replay_comparable": True}))
