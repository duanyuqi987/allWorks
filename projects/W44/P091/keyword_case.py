"""使用上游关键词规则验证本机输入的允许和阻断两种结果。"""

import asyncio
import json
import os
from pathlib import Path
from types import SimpleNamespace

from guardrails.exceptions import GuardrailTripwireTriggered
from guardrails.runtime import ConfigBundle, GuardrailConfig, instantiate_guardrails, run_guardrails


async def evaluate(text, checks):
    """调用 Guardrails 执行器并返回实际输出。"""
    return await run_guardrails(SimpleNamespace(), text, "text/plain", checks, raise_guardrail_errors=True)


async def main():
    """校验独立词、大小写和非目标文本的处理。"""
    bundle = ConfigBundle(guardrails=[GuardrailConfig(
        name="Keyword Filter", config={"keywords": ["reserved"]},
    )])
    checks = instantiate_guardrails(bundle)
    passed = await evaluate("Workcell inspection complete.", checks)
    assert len(passed) == 1 and not passed[0].tripwire_triggered
    try:
        await evaluate("This fixture is RESERVED.", checks)
    except GuardrailTripwireTriggered:
        blocked = True
    else:
        raise AssertionError("known keyword did not trigger the configured guardrail")
    output = json.dumps({"clean_allowed": True, "configured_term_blocked": blocked})
    (Path(os.environ["EW_RUN_DIR"]) / "metrics.json").write_text(output + "\n")
    print(output)


if __name__ == "__main__":
    asyncio.run(main())
