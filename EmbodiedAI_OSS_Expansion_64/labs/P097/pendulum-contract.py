#!/usr/bin/env python3
"""用相同的官方摆杆模型核对 MuJoCo 与 MuJoCo Warp 批量步进。"""

import json
import os
from pathlib import Path

import mujoco
import mujoco_warp
import numpy as np
import warp


def roll(model, device, steps):
    """让两个共享初值的 Warp 世界各步进指定帧数。"""
    host = mujoco.MjData(model)
    with warp.ScopedDevice(device):
        native = mujoco_warp.put_model(model)
        data = mujoco_warp.put_data(model, host, nworld=2)
        for _ in range(steps):
            mujoco_warp.step(native, data)
        warp.synchronize_device()
        return data.qpos.numpy()


def main():
    """核对批次、基础 CPU 控件和独立 CUDA 后端 16 步的位置。"""
    steps = 16
    path = Path(os.environ["EW_REPO"]) / "mujoco_warp/test_data/pendula.xml"
    model = mujoco.MjModel.from_xml_path(str(path))
    reference = mujoco.MjData(model)
    for _ in range(steps):
        mujoco.mj_step(model, reference)
    cpu = roll(model, "cpu", steps)
    gpu = roll(model, "cuda:0", steps)
    assert cpu.shape == gpu.shape == (2, model.nq)
    assert np.isfinite(cpu).all() and np.isfinite(gpu).all()
    result = dict(worlds=2, steps=steps, nq=model.nq,
                  cpu_batch_max_abs=float(np.max(np.abs(cpu[0] - cpu[1]))),
                  gpu_batch_max_abs=float(np.max(np.abs(gpu[0] - gpu[1]))),
                  cpu_to_mujoco_max_abs=float(np.max(np.abs(cpu - reference.qpos))),
                  gpu_to_mujoco_max_abs=float(np.max(np.abs(gpu - reference.qpos))))
    output = json.dumps(result, ensure_ascii=False)
    (Path(os.environ["EW_RUN_DIR"]) / "metrics.json").write_text(output + "\n")
    print(output)
    assert result["cpu_batch_max_abs"] == result["gpu_batch_max_abs"] == 0.0
    assert result["cpu_to_mujoco_max_abs"] < 2e-4 and result["gpu_to_mujoco_max_abs"] < 2e-4


if __name__ == "__main__":
    main()
