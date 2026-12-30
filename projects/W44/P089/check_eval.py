"""核对本地 Echo 夹具的规则判断和失败统计。"""

import json
import os
from pathlib import Path
import sys


def main():
    """检查运行格式和逐条结果，保留 CLI 返回值。"""
    run = Path(os.environ["EW_RUN_DIR"])
    records = json.loads((run / "results.json").read_text())["results"]["results"]
    passes = [row["success"] for row in records]
    expected = [True] if sys.argv[1] == "official" else [True, False]
    assert passes == expected, passes
    metrics = json.dumps({"outcomes": passes, "cli_exit": int(sys.argv[2])})
    (run / "metrics.json").write_text(metrics + "\n")
    print(metrics)


if __name__ == "__main__":
    main()
