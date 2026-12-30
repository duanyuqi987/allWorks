"""从官方训练输出与本轮生成的检查点提取验收指标。"""

import hashlib
import json
import math
from pathlib import Path
import re
import sys


def read_training_log(log):
    """确认 CUDA 仿真实际报告了指定环境数、采样数和有限损失。"""
    assert re.search(r"Environment device\s*:\s*cuda:0", log), "训练日志缺少 CUDA 仿真设备"
    assert re.search(r"Number of environments\s*:\s*2\b", log), "训练日志缺少两个并行环境"
    assert re.findall(r"Learning iteration (\d+)/1\b", log) == ["0"], "未完成一轮训练"
    assert re.findall(r"Total timesteps:\s*(\d+)", log) == ["32"], "实际采样数应为 32"
    losses = {}
    for key in ("value_function", "surrogate", "entropy"):
        match = re.search(rf"^\s*(?:Mean )?{key}(?: loss)?:\s*(\S+)", log, re.MULTILINE)
        assert match and math.isfinite(float(match[1])), f"训练日志缺少有限的 {key}"
        losses[key] = float(match[1])
    return losses


def collect_training_metrics(run):
    """检查唯一的训练检查点并保存供回放验证的 SHA-256。"""
    losses = read_training_log((run / "stdout.log").read_text(encoding="utf-8"))
    checkpoints = list(run.glob("logs/rsl_rl/*/*/model_0.pt"))
    assert len(checkpoints) == 1 and checkpoints[0].stat().st_size, "短训练缺少有效的检查点"
    checkpoint = checkpoints[0]
    return {
        "task": "Isaac-Cartpole-v0", "device": "cuda:0", "environments": 2, "seed": 42,
        "iterations": 1, "timesteps": 32, "logged_ppo_losses": losses,
        "checkpoint": str(checkpoint.relative_to(run)), "checkpoint_bytes": checkpoint.stat().st_size,
        "checkpoint_sha256": hashlib.sha256(checkpoint.read_bytes()).hexdigest(),
    }


if __name__ == "__main__":
    run_dir = Path(sys.argv[1])
    payload = json.dumps(collect_training_metrics(run_dir), indent=2, allow_nan=False)
    (run_dir / "metrics.json").write_text(payload + "\n", encoding="utf-8")
    print(payload, flush=True)
