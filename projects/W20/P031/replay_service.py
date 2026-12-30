"""用真实 DROID 样例在隔离回环复现官方 ReplayPolicy 调用。"""

import json
import os
import runpy
import subprocess
import sys
from functools import lru_cache
from pathlib import Path

import numpy as np

from gr00t.configs.data.embodiment_configs import MODALITY_CONFIGS
from gr00t.data.dataset import lerobot_episode_loader as loader_module
from gr00t.data.utils import parse_observation_gr00t
from gr00t.policy.server_client import PolicyClient


ROOT = Path(os.environ["EW_ROOT"])
RUN = Path(os.environ["EW_RUN_DIR"])
DATASET = ROOT / "assets/P031/droid_sample"
CONFIG = MODALITY_CONFIGS["oxe_droid_relative_eef_relative_joint"]
SERVER = ROOT / "cache/P031/source/gr00t/eval/run_gr00t_server.py"
FFMPEG = Path(os.environ.get("P031_FFMPEG", "/home/ps/anaconda3/envs/lanyue-vla-robocasa/bin/ffmpeg"))
HEIGHT, WIDTH, CHANNELS = 180, 320, 3
MODEL_HORIZON, EXECUTION_HORIZON = 40, 8


@lru_cache(maxsize=2)
def decode(path):
    """解码单轨官方 RGB 视频成连续的帧数组。"""
    raw = subprocess.check_output([
        str(FFMPEG), "-v", "error", "-threads", "2", "-i", path, "-an", "-sn", "-dn",
        "-pix_fmt", "rgb24", "-f", "rawvideo", "-threads", "1", "pipe:1",
    ], timeout=30)
    return np.frombuffer(raw, dtype=np.uint8).reshape(-1, HEIGHT, WIDTH, CHANNELS)


def frames_by_index(path, indices, decoder_kwargs=None):
    """向上游数据加载器返回 RGB NHWC 数组。"""
    if len(indices) == 0:
        return np.empty((0, HEIGHT, WIDTH, CHANNELS), dtype=np.uint8)
    return decode(path)[indices]


def observe(frame, step):
    """用官方模态时间偏移组装真实摄像头、状态和文本输入。"""
    result = {}
    for modality in ("video", "state"):
        config = CONFIG[modality]
        indices = np.clip(step + np.asarray(config.delta_indices), 0, len(frame) - 1)
        for key in config.modality_keys:
            label = f"{modality}.{key}"
            values = np.stack(frame[label].iloc[indices].to_list())
            result[label] = values.astype(np.float32) if modality == "state" else values
    language = CONFIG["language"].modality_keys[0]
    result[language] = str(frame[f"language.{language}"].iloc[step])
    return parse_observation_gr00t(result, CONFIG)


def verify_chunk(client, data, start, episode):
    """逐元素比较服务返回的 40 帧动作和 DROID 原始动作片段。"""
    actions, info = client.get_action(observe(data, start))
    assert info == {"current_step": start, "episode_length": len(data), "episode_index": episode}
    assert set(actions) == set(CONFIG["action"].modality_keys)
    expected_indices = np.clip(np.arange(start, start + MODEL_HORIZON), 0, len(data) - 1)
    shapes = {}
    for key, values in actions.items():
        expected = np.stack(data[f"action.{key}"].iloc[expected_indices]).astype(np.float32)
        np.testing.assert_array_equal(values, expected[None])
        assert np.isfinite(values).all()
        shapes[key] = list(values.shape)
    return shapes


def verify_invalid_observation(client, data):
    """用错误 RGB 通道数验证严格输入校验。"""
    observation = observe(data, 0)
    key = CONFIG["video"].modality_keys[0]
    observation["video"][key] = observation["video"][key][..., :1]
    try:
        client.get_action(observation)
    except RuntimeError as exc:
        if "channel" not in str(exc) and "Server error" not in str(exc):
            raise
    else:
        raise AssertionError("malformed video accepted")


def exercise_episode(client, dataset, episode, contract):
    """检查复位、8 帧执行步距和尾段动作复制。"""
    data = dataset[episode]
    expected = {0: 167, 1: 266, 2: 411}
    assert len(data) == expected[episode]
    assert client.reset({"episode_index": episode})["current_step"] == 0
    if contract:
        verify_invalid_observation(client, data)
    shapes = verify_chunk(client, data, 0, episode)
    verify_chunk(client, data, EXECUTION_HORIZON, episode)
    ending = len(data) - 3
    assert client.reset({"step_index": ending})["current_step"] == ending
    verify_chunk(client, data, ending, episode)
    return {"episode": episode, "rows": len(data), "action_shapes": shapes, "exact_chunks": 3, "padded_rows": 37}


def run_client(contract):
    """检查上游客户端往返并仅保存汇总数字。"""
    dataset = loader_module.LeRobotEpisodeLoader(DATASET, CONFIG)
    with PolicyClient("127.0.0.1", 5555, timeout_ms=30000) as client:
        assert client.ping(), "the replay server is not ready"
        episodes = [0] if contract else [1, 2]
        results = [exercise_episode(client, dataset, episode, contract) for episode in episodes]
        client.kill_server()
    metrics = {"camera_shape": [1, 2, HEIGHT, WIDTH, CHANNELS], "input_fps": dataset.fps,
               "action_horizon": MODEL_HORIZON, "execution_horizon": EXECUTION_HORIZON,
               "episodes": results, "invalid_observation_rejected": contract}
    (RUN / "metrics.json").write_text(json.dumps(metrics, indent=2) + "\n")
    print(json.dumps(metrics))


if __name__ == "__main__":
    loader_module.get_frames_by_indices = frames_by_index
    if "--server" in sys.argv:
        sys.argv = [str(SERVER), "--dataset-path", str(DATASET), "--device", "cpu", "--host", "127.0.0.1",
                    "--embodiment-tag", "OXE_DROID_RELATIVE_EEF_RELATIVE_JOINT", "--execution-horizon", "8"]
        runpy.run_path(str(SERVER), run_name="__main__")
    else:
        run_client("--contract" in sys.argv)
