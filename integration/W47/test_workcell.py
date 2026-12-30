"""运行真实观测驱动的 W47 模拟收据和 W48 故障回归。"""

import copy
import json
import os
from pathlib import Path
import unittest

from workcell import graph, make_events


ROOT = Path(os.environ["EW_ROOT"])
RUN = Path(os.environ["EW_RUN_DIR"])
VISION = ROOT / "runs/W06/P036/20261229T100003Z-official.r6ouFE/case/metrics.json"
VAD = ROOT / "runs/W29/P050/20261229T101735Z-official.zQT8m4/metrics.json"


def state_for(events):
    """为输入观测创建初始空账本和与其对应的虚拟回执。"""
    return {"events": events, "clock_ms": 1300, "ledger": {},
            "receipt": {"action_id": "vision-001", "confirmed": True,
                        "kind": "simulated_receipt"}}


class WorkcellTests(unittest.TestCase):
    """核对状态机的终点、重复和恢复条件。"""

    def setUp(self):
        """从已通过的真实 CPU 模型运行读取可追溯的输入。"""
        self.events = make_events(VISION, VAD)

    def test_completed_then_duplicate_after_restart(self):
        """重复输入和重载账本只能确认一次相同任务。"""
        state = state_for(self.events)
        initial = graph().invoke(state)
        self.assertEqual(initial["decision"], "completed")
        self.assertEqual(len(initial["ledger"]), 1)
        self.assertEqual(initial["ledger"]["vision-001"]["kind"], "simulated_receipt")
        checkpoint = RUN / "ledger.json"
        checkpoint.write_text(json.dumps(initial["ledger"], ensure_ascii=False) + "\n")
        state["ledger"] = json.loads(checkpoint.read_text())
        again = graph().invoke(state)
        self.assertEqual(again["decision"], "duplicate")
        self.assertEqual(again["ledger"], initial["ledger"])
        evidence = {"initial": initial, "resumed": again}
        (RUN / "evidence.json").write_text(json.dumps(evidence, ensure_ascii=False, indent=2) + "\n")

    def test_timeout_then_recover(self):
        """缺回执时保持等待，回执到达后才累计任务。"""
        state = state_for(self.events)
        receipt = state.pop("receipt")
        waiting = graph().invoke(state)
        self.assertEqual(waiting["decision"], "waiting")
        self.assertEqual(waiting["ledger"], {})
        waiting["receipt"] = receipt
        recovered = graph().invoke(waiting)
        self.assertEqual(recovered["decision"], "completed")

    def test_bad_events_do_not_create_receipt(self):
        """注入缺失、过期、乱序和低置信观测，账本均保持为空。"""
        bad_order = copy.deepcopy(self.events)
        bad_order[1]["stamp_ms"] = 900
        low_score = copy.deepcopy(self.events)
        low_score[0]["confidence"] = 0.1
        scenarios = [
            ("missing_input", self.events[:1], 1300),
            ("stale", self.events, 4000),
            ("out_of_order", bad_order, 1300),
            ("low_confidence", low_score, 1300),
        ]
        for expected, events, clock in scenarios:
            with self.subTest(expected=expected):
                state = state_for(events)
                state["clock_ms"] = clock
                result = graph().invoke(state)
                self.assertEqual(result["decision"], expected)
                self.assertEqual(result["ledger"], {})


if __name__ == "__main__":
    unittest.main(verbosity=2)
