"""执行 Agents SDK 官方工具结构，使用官方 ScriptedModel 做本地验收。"""

import json
import unittest

from agents import Agent, Runner, function_tool, set_tracing_disabled
from agents.testing import ScriptedModel, assistant_message, function_call


class WorkflowTests(unittest.TestCase):
    """核对真实 Runner 的工具输入、执行、回执和错误行为。"""

    def exercise(self, arguments):
        """将脚本化模型响应交给真实工具调度器，记录工具调用。"""
        seen = []

        @function_tool
        def lookup_status(task_id: str) -> str:
            """返回一个合成工位任务的当前状态。"""
            seen.append(task_id)
            return json.dumps({"task_id": task_id, "status": "ready"})

        model = ScriptedModel([
            [function_call("lookup_status", arguments, call_id="status_1")],
            [assistant_message("workflow complete")],
        ])
        agent = Agent(name="local-workcell", model=model, tools=[lookup_status])
        result = Runner.run_sync(agent, "Check task A-1.", max_turns=2)
        model.assert_complete()
        self.assertEqual(len(model.calls), 2)
        self.assertEqual(result.final_output, "workflow complete")
        receipts = [item.output for item in result.new_items if item.type == "tool_call_output_item"]
        self.assertEqual(len(receipts), 1)
        return seen, receipts[0]

    def test_tool_success(self):
        """合法字段穿过 SDK 参数校验并进入真实函数。"""
        seen, receipt = self.exercise({"task_id": "A-1"})
        self.assertEqual(seen, ["A-1"])
        self.assertEqual(json.loads(receipt), {"task_id": "A-1", "status": "ready"})

    def test_missing_tool_field(self):
        """缺少必填字段时，真实函数不执行且工具回执报告错误。"""
        seen, receipt = self.exercise({})
        self.assertEqual(seen, [])
        self.assertRegex(str(receipt).lower(), "error|invalid")


if __name__ == "__main__":
    set_tracing_disabled(True)
    unittest.main(verbosity=2)
