"""用 Kit 测试运行器执行已安装的 Isaac Sim 原版测试。"""

import hashlib
from importlib.metadata import version
import json
import os
from pathlib import Path
from time import monotonic

from isaacsim import SimulationApp


def run_simulation_context_tests(app):
    """运行发行包中的单例和默认场景单位测试，最多等待 40 秒。"""
    from isaacsim.core.api.tests import test_simulation_context
    from omni.kit.test import run_tests

    names = ("test_singleton", "test_set_defaults")
    completed = []
    run_tests([test_simulation_context.TestSimulationContext(name) for name in names], completed.append)
    deadline = monotonic() + 40
    while not completed and monotonic() < deadline:
        app.update()
    assert completed, "Kit 未返回测试结果"
    result = completed[0]
    assert result.wasSuccessful() and result.testsRun == len(names) and not result.skipped
    source = Path(test_simulation_context.__file__)
    return {"isaacsim": version("isaacsim"), "source": str(source),
            "source_sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
            "tests": list(names), "passed": result.testsRun}


def main():
    """启动无头 Kit，保存可核对的测试结果。"""
    app = SimulationApp({"headless": True, "fast_shutdown": False, "extra_args": ["--enable", "omni.kit.test"]})
    try:
        payload = json.dumps(run_simulation_context_tests(app), indent=2)
        Path(os.environ["P101_METRICS"]).write_text(payload + "\n", encoding="utf-8")
        print(payload, flush=True)
    finally:
        app.close()


if __name__ == "__main__":
    main()
