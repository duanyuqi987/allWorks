"""用 DSPy 签名调用隔离的本地模型，断言两个分类输入的输出。"""

import json
import os
from pathlib import Path
from typing import Literal

import dspy
from dspy.utils.exceptions import AdapterParseError


class SelectColor(dspy.Signature):
    """Return the stated color, either red or blue."""

    text: str = dspy.InputField()
    color: Literal["red", "blue"] = dspy.OutputField()


def verify_invalid_color(adapter):
    """确认签名会拒绝枚举范围外的输出。"""
    try:
        adapter.parse(SelectColor, '{"color": "green"}')
    except AdapterParseError:
        return
    raise AssertionError("enum output outside the signature was accepted")


def main():
    """用官方 Predict 与 JSON 适配器测试两条观察，并写出输出。"""
    lm = dspy.LM(
        "openai/workcell", api_base=os.environ["EW_LOCAL_API"],
        api_key="local-only", temperature=0, max_tokens=96, cache=False,
    )
    adapter = dspy.JSONAdapter()
    dspy.configure(lm=lm, adapter=adapter)
    predict = dspy.Predict(SelectColor)
    observed = {
        item: predict(text=f"The marker is {item}.").color
        for item in ("red", "blue")
    }
    assert observed == {"red": "red", "blue": "blue"}, observed
    verify_invalid_color(adapter)
    output = json.dumps({"predictions": observed, "invalid_color_rejected": True})
    (Path(os.environ["EW_RUN_DIR"]) / "metrics.json").write_text(output + "\n")
    print(output)


if __name__ == "__main__":
    main()
