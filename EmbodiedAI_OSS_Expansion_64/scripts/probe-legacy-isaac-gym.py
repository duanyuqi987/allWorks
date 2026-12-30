#!/usr/bin/python3
"""核对本工作区常用解释器是否能定位独立的 Isaac Gym 运行时。"""

import json
import os
from pathlib import Path
import subprocess


def main():
    """只查询模块位置，保留解释器版本与原始命令的对应证据。"""
    paths = [Path("/usr/bin/python3"), Path("/home/ps/anaconda3/envs/isaaclab/bin/python"),
             Path("/home/ps/anaconda3/envs/lanyue-vla-dev/bin/python")]
    command = ('import importlib.util, json, sys; '
               'gym=importlib.util.find_spec("isaacgym"); '
               'print(json.dumps({"python":sys.version.split()[0],"isaacgym":gym.origin if gym else None}))')
    items = []
    for path in paths:
        if path.is_file():
            raw = subprocess.check_output([str(path), "-c", command], text=True, timeout=12)
            items.append(dict(json.loads(raw), executable=str(path)))
    output = json.dumps({"project": os.environ["EW_PROJECT"], "interpreters": items}, ensure_ascii=False)
    (Path(os.environ["EW_RUN_DIR"]) / "metrics.json").write_text(output + "\n")
    print(output)
    return int(not any(item["isaacgym"] for item in items))


if __name__ == "__main__":
    raise SystemExit(main())
