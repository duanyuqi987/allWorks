#!/usr/bin/python3
"""检查真实 CUDA 测试所覆盖的无效深度边界并记录用例数量。"""

import json
import sys
from pathlib import Path
from xml.etree import ElementTree


report = Path(sys.argv[1])
root = ElementTree.parse(report).getroot()
cases = root.findall(".//testcase")
assert len(cases) == 5
assert all("InvalidDepthHandling" in case.attrib["name"] and case.find("failure") is None for case in cases)
assert all(case.attrib["result"] == "completed" and case.find("skipped") is None for case in cases)
result = {"cases": len(cases), "failed": 0, "case_names": [c.attrib["classname"] for c in cases]}
output = json.dumps(result, ensure_ascii=False)
report.with_name("metrics.json").write_text(output + "\n")
print(output)
