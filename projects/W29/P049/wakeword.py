"""用上游 WAV 和零输入验证 Alexa 唤醒词的 16 kHz PCM 推理。"""

import json
import os
from pathlib import Path
import wave

import numpy as np
from openwakeword.model import Model


def read_clip(path):
    """读取上游单声道 PCM 样本并检查输入约定。"""
    with wave.open(str(path), "rb") as clip:
        assert (clip.getframerate(), clip.getnchannels(), clip.getsampwidth()) == (16000, 1, 2)
        return np.frombuffer(clip.readframes(clip.getnframes()), dtype="<i2")


def peak(model, clip):
    """清除流历史后返回 80 ms 分块的峰值。"""
    model.reset()
    frames = model.predict_clip(clip, chunk_size=1280)
    scores = [item["alexa"] for item in frames]
    assert scores and all(0 <= score <= 1 for score in scores)
    return len(scores), float(max(scores))


def main():
    """按 README 的 predict_clip 调用检查正负样本。"""
    repo = Path(os.environ["EW_REPO"])
    clip = read_clip(repo / "tests/data/alexa_test.wav")
    model = Model(wakeword_models=["alexa"], inference_framework="onnx")
    frames, positive = peak(model, clip)
    _, negative = peak(model, np.zeros_like(clip))
    assert positive > 0.5 > negative, (positive, negative)
    result = {"sample_rate": 16000, "frames": frames, "positive_peak": positive, "silence_peak": negative}
    print(json.dumps(result))
    (Path(os.environ["EW_RUN_DIR"]) / "metrics.json").write_text(json.dumps(result) + "\n")


if __name__ == "__main__":
    main()
