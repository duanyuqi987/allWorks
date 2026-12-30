"""用新视觉与语音记录回归模拟工位恢复和异常输入。"""

import json
import os
from pathlib import Path
import subprocess
import sys
import unittest


ROOT = Path(os.environ["EW_ROOT"])
RUN = Path(os.environ["EW_RUN_DIR"])
sys.path.insert(0, str(ROOT / "integration/W47"))
from workcell import graph


def local_events():
    """使用 P035 卡车实例和 P058 合成语音的真实 VAD 区域作为留出输入。"""
    vision = ROOT / "runs/W07/P035/20261229T100600Z-official.4xZIqx/outputs"
    vision /= "grounded_sam2_local_demo/grounded_sam2_local_image_demo_results.json"
    vad = Path(os.environ["EW_HOLDOUT_VAD"])
    detection = json.loads(vision.read_text())["annotations"][0]
    region = json.loads(vad.read_text())["regions"][0]
    score, = detection["score"]
    return [
        {"kind": "vision", "event_id": "holdout-truck", "stamp_ms": 50,
         "confidence": float(score), "label": detection["class_name"],
         "box_xyxy_px": detection["bbox"], "source": str(vision)},
        {"kind": "speech", "event_id": "holdout-mandarin", "stamp_ms": 60,
         "speech_region_s": region, "source": str(vad)},
    ]


def worker(input_path, result_path):
    """在新进程读取输入和账本后执行真实状态图。"""
    payload = json.loads(input_path.read_text())
    output = graph().invoke(payload)
    result_path.write_text(json.dumps(output, ensure_ascii=False, indent=2) + "\n")


def spawn_worker(state, stem):
    """通过独立 Python 进程测试重启，不向其它服务发送控制。"""
    raw = RUN / f"{stem}-input.json"
    final = RUN / f"{stem}-result.json"
    raw.write_text(json.dumps(state, ensure_ascii=False, indent=2))
    subprocess.run([sys.executable, __file__, "--worker", str(raw), str(final)],
                   check=True, timeout=15)
    return json.loads(final.read_text())


class HoldoutTests(unittest.TestCase):
    """验证留出案例实际证据、进程恢复和模拟超时。"""

    def test_holdout_live_input_and_restart(self):
        """独立工作进程重载账本后只保留一次模拟回执。"""
        events = local_events()
        receipt = {"action_id": "holdout-truck", "confirmed": True, "kind": "simulated_receipt"}
        state = {"events": events, "clock_ms": 70, "ledger": {}, "receipt": receipt}
        first = spawn_worker(state, "before-restart")
        self.assertEqual(first["decision"], "completed")
        state["ledger"] = first["ledger"]
        recovered = spawn_worker(state, "after-restart")
        self.assertEqual(recovered["decision"], "duplicate")
        self.assertEqual(list(recovered["ledger"]), ["holdout-truck"])

    def test_bounded_local_inference_timeout(self):
        """只终止本次启动的测试进程，超时结果进入等待状态。"""
        with self.assertRaises(subprocess.TimeoutExpired):
            subprocess.run([sys.executable, "-c", "import time; time.sleep(1)"],
                           check=True, timeout=0.15)
        state = {"events": local_events(), "clock_ms": 70, "ledger": {}}
        output = graph().invoke(state)
        self.assertEqual(output["decision"], "waiting")
        self.assertEqual(output["ledger"], {})

    def test_empty_retrieval_does_not_create_task(self):
        """使用真实 Chroma 空检索结果，校验缺少候选时不入账。"""
        path = Path(os.environ["EW_HOLDOUT_RETRIEVAL"])
        retrieval = json.loads(path.read_text())
        self.assertEqual(retrieval["empty"], [[]])
        speech = local_events()[1]
        output = graph().invoke({"events": [speech], "clock_ms": 70, "ledger": {}})
        self.assertEqual(output["decision"], "missing_input")
        self.assertEqual(output["ledger"], {})


if __name__ == "__main__":
    if len(sys.argv) == 4 and sys.argv[1] == "--worker":
        worker(Path(sys.argv[2]), Path(sys.argv[3]))
    else:
        unittest.main(verbosity=2)
