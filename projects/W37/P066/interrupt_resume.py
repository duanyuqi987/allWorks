"""运行 LangGraph 官方中断与恢复接口的本地短例。"""

import unittest
from typing import TypedDict

from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph import END, START, StateGraph
from langgraph.types import Command, interrupt


class State(TypedDict, total=False):
    """在内存检查点中保存任务和人工确认结果。"""

    request: str
    approved: bool
    result: str


def confirm(state):
    """中断等待确认，恢复时把外部布尔回答写回图状态。"""
    response = interrupt({"request": state["request"]})
    return {"approved": bool(response)}


def finish(state):
    """输出通过或拒绝两种可观测的终点。"""
    return {"result": "completed" if state["approved"] else "rejected"}


def compile_graph():
    """把官方 StateGraph 结构编译到进程内检查点。"""
    builder = StateGraph(State)
    builder.add_node("confirm", confirm)
    builder.add_node("finish", finish)
    builder.add_edge(START, "confirm")
    builder.add_edge("confirm", "finish")
    builder.add_edge("finish", END)
    return builder.compile(checkpointer=InMemorySaver())


class InterruptTests(unittest.TestCase):
    """验证同一线程恢复与不同线程状态隔离。"""

    def test_resume(self):
        """中断时保持请求，续接后合并确认与终点。"""
        graph = compile_graph()
        config = {"configurable": {"thread_id": "a-1"}}
        pending = graph.invoke({"request": "review workcell"}, config=config)
        self.assertEqual(pending["__interrupt__"][0].value, {"request": "review workcell"})
        self.assertEqual(graph.get_state(config).next, ("confirm",))
        finished = graph.invoke(Command(resume=True), config=config)
        self.assertEqual(finished, {"request": "review workcell", "approved": True,
                                    "result": "completed"})
        self.assertEqual(graph.get_state(config).next, ())
        print(finished)

    def test_separate_thread(self):
        """两个线程各有自己的暂停与否决状态。"""
        graph = compile_graph()
        a = {"configurable": {"thread_id": "a"}}
        b = {"configurable": {"thread_id": "b"}}
        for config, request in ((a, "first"), (b, "second")):
            graph.invoke({"request": request}, config=config)
        self.assertEqual(graph.invoke(Command(resume=False), config=b)["result"], "rejected")
        self.assertEqual(graph.get_state(a).values, {"request": "first"})


if __name__ == "__main__":
    unittest.main(verbosity=2)
