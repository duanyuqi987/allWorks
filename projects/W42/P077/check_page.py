"""验证 MCP 返回的页面快照含预期文字。"""

import json
import os
from pathlib import Path
import sys


def main():
    """检查实际工具回复而后追加断言结果。"""
    path = Path(os.environ["EW_RUN_DIR"]) / "metrics.json"
    record = json.loads(path.read_text())
    expected = sys.argv[1]
    content = record["local_tool_result"]["content"]
    snapshots = sorted(path.parent.glob(".playwright-mcp/page-*.yml"))
    assert snapshots, content
    snapshot = snapshots[-1]
    assert expected in snapshot.read_text(), snapshot.read_text()
    record["snapshot"] = str(snapshot.relative_to(path.parent))
    record["expected_page_text"] = expected
    path.write_text(json.dumps(record, ensure_ascii=False) + "\n")
    print(f"Verified page text: {expected}")


if __name__ == "__main__":
    main()
