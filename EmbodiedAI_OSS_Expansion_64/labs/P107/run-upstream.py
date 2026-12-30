#!/usr/bin/env python3
"""执行固定源码中的观测与 PickCube 单环境测试。"""

import os
from pathlib import Path

import gymnasium as gym
import mani_skill
import pytest

from software_backend import software_backend


def main():
    """给原版测试配置实测可用的渲染设备，并保留上游断言。"""
    tests = Path(os.environ["PYTHONPATH"]) / "tests"
    assert Path(mani_skill.__file__).is_relative_to(tests.parent)
    with software_backend() as render_device:
        gym.spec("PickCube-v1").kwargs["render_backend"] = render_device
        return pytest.main([
            "-q", "-p", "no:cacheprovider", str(tests / "structs/test_obs_mode_struct.py"),
            str(tests / "structs/test_pose.py"),
            str(tests / "test_envs.py::test_all_envs[PickCube-v1]"),
            str(tests / "test_envs.py::test_envs_obs_modes[state-PickCube-v1]"),
            str(tests / "test_envs.py::test_envs_obs_modes[rgb+depth+segmentation-PickCube-v1]"),
        ])


if __name__ == "__main__":
    raise SystemExit(main())
