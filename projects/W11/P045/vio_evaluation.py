"""将 TUM-VI 的参考和 ORB-SLAM3 双目惯性输出统一到 TUM 文本后计算误差。"""

from decimal import Decimal
import json
from pathlib import Path
import re
import sys

from trajectory import evaluate, unit_checks


def normalize_trajectory(path, output, mocap):
    """把纳秒转成秒，并将 Mocap 四元数转换为 xyzw。"""
    def convert(row):
        fields = row.replace(",", " ").split()
        xyz = fields[1:4]
        q = fields[5:8] + fields[4:5] if mocap else fields[4:8]
        assert len(xyz + q) == 7
        timestamp = Decimal(fields[0]) / Decimal(10**9)
        return " ".join([format(timestamp, ".9f"), *xyz, *q])

    lines = [line for line in path.read_text().splitlines() if line and not line.startswith("#")]
    assert len(lines) >= 100
    output.write_text("\n".join(convert(line) for line in lines) + "\n")


def main():
    """验证转换后的位姿覆盖率，记录回环日志和跟踪耗时。"""
    reference, estimate, timestamps, run_log = map(Path, sys.argv[1:])
    directory = estimate.parent
    reference_tum = directory / "mocap-groundtruth.tum"
    estimate_tum = directory / "stereo-vio-estimate.tum"
    normalize_trajectory(reference, reference_tum, mocap=True)
    normalize_trajectory(estimate, estimate_tum, mocap=False)
    frames = sum(1 for line in timestamps.read_text().splitlines() if line and not line.startswith("#"))
    unit_checks()
    metrics = evaluate(reference_tum, estimate_tum, frames)
    metrics["stereo_pairs"] = metrics.pop("rgb_depth_pairs")
    log = run_log.read_text()
    metrics["loop_detections"] = log.count("*Loop detected")
    match = re.search(r"median tracking time: (\S+)", log)
    if match:
        metrics["median_tracking_seconds"] = float(match[1])
    report = json.dumps(metrics, indent=2)
    (directory / "metrics.json").write_text(report + "\n")
    print(report)


if __name__ == "__main__":
    main()
