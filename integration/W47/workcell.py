"""把实际视觉、语音观测接入 LangGraph 模拟工位账本。"""

import json
from pathlib import Path
from typing import TypedDict

from langgraph.graph import END, START, StateGraph


class WorkcellState(TypedDict, total=False):
    """单笔虚拟作业使用的事件、模拟回执和账本结果。"""

    events: list[dict]
    receipt: dict
    ledger: dict
    clock_ms: int
    decision: str
    action_id: str
    report: str


def decide(state):
    """按原顺序校验观测、新鲜度和置信度，生成虚拟作业键。"""
    events = state["events"]
    if len(events) != 2 or [event["kind"] for event in events] != ["vision", "speech"]:
        return {"decision": "missing_input"}
    origin, voice = events
    if origin["stamp_ms"] > voice["stamp_ms"]:
        return {"decision": "out_of_order"}
    if any(not 0 <= state["clock_ms"] - event["stamp_ms"] <= 2000 for event in events):
        return {"decision": "stale"}
    if origin["confidence"] < 0.5:
        return {"decision": "low_confidence"}
    return {"decision": "candidate", "action_id": origin["event_id"]}


def reconcile(state):
    """仅接收当前任务的模拟回执，并对重复作业保持幂等。"""
    if state["decision"] != "candidate":
        return {}
    action_id, ledger = state["action_id"], state["ledger"]
    if action_id in ledger:
        return {"decision": "duplicate"}
    receipt = state.get("receipt", {})
    if receipt.get("action_id") != action_id or receipt.get("confirmed") is not True:
        return {"decision": "waiting"}
    updated = dict(ledger)
    updated[action_id] = receipt
    return {"decision": "completed", "ledger": updated}


def report(state):
    """由账本和当前判定生成可审计的文字输出。"""
    return {"report": f"已确认任务 {len(state['ledger'])} 项。当前状态 {state['decision']}。"}


def graph():
    """编译不含外部工具的模拟工位图。"""
    builder = StateGraph(WorkcellState)
    builder.add_node("decide", decide)
    builder.add_node("reconcile", reconcile)
    builder.add_node("report", report)
    builder.add_edge(START, "decide")
    builder.add_edge("decide", "reconcile")
    builder.add_edge("reconcile", "report")
    builder.add_edge("report", END)
    return builder.compile()


def make_events(vision_path: Path, vad_path: Path):
    """把本机真实运行的短语和语音区域转成可回溯的仿真事件。"""
    vision = json.loads(vision_path.read_text())
    vad = json.loads(vad_path.read_text())
    label, score = vision["phrases"][0].rstrip(")").split("(")
    return [
        {"kind": "vision", "event_id": "vision-001", "stamp_ms": 1000, "confidence": float(score),
         "label": label, "box_cxcywh": vision["boxes_cxcywh_normalized"][0],
         "source": str(vision_path)},
        {"kind": "speech", "event_id": "speech-001", "stamp_ms": 1200,
         "speech_region_s": vad["regions"][0], "source": str(vad_path)},
    ]
