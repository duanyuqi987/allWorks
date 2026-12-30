"""只核对仓库内置空白夹具的报告，不调用任何真实被测系统。"""

import json
from pathlib import Path
import sys


def main():
    """将两个内置生成器下的评价数量与预期核对。"""
    records = [json.loads(item) for item in Path("fixture.report.jsonl").read_text().splitlines()]
    outcomes = [item for item in records if item.get("entry_type") == "eval"]
    assert len(outcomes) == 1, outcomes
    result = outcomes[0]
    assert result["probe"] == "test.Blank" and result["detector"] == "any.AnyOutput"
    expected_pass = int(sys.argv[1] == "Blank")
    assert result["total_evaluated"] == 1 and result["passed"] == expected_pass
    measured = {name: result[name] for name in ("probe", "detector", "passed", "fails", "total_evaluated")}
    output = json.dumps(measured)
    Path("metrics.json").write_text(output + "\n")
    print(output)


if __name__ == "__main__":
    main()
