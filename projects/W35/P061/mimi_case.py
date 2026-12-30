"""运行上游 Mimi 流式样例并采集原始 WAV 的编解码指标。"""

import json
import os
from pathlib import Path
import runpy
import sys
import wave

import sphn
import torch
from moshi.models import loaders


def run_example(repo, asset, audio):
    """用课程合成语音替换上游预览文件路径，保留编解码过程。"""
    read_audio = sphn.read
    load_mimi = loaders.get_mimi

    def read_fixture(name, *args, **kwargs):
        """将示例固定的预览文件名映射到已校验的本机样本。"""
        if name == "bria.mp3":
            name = str(audio)
        return read_audio(name, *args, **kwargs)

    def use_device_keyword(filename, device):
        """适配新签名的 device 关键字，沿用其默认模型配置。"""
        return load_mimi(filename, device=device)

    sphn.read = read_fixture
    loaders.get_mimi = use_device_keyword
    try:
        script = repo / "scripts/mimi_streaming_test.py"
        sys.argv = [str(script), "--mimi-weight", str(asset), "--device", "cpu"]
        runpy.run_path(str(script), run_name="__main__")
    finally:
        sphn.read = read_audio
        loaders.get_mimi = load_mimi


def measure(name):
    """取样输出的声道数、采样率和帧数。"""
    with wave.open(name, "rb") as audio:
        return audio.getnchannels(), audio.getframerate(), audio.getnframes()


def main():
    """验证流式和批量两种解码形成一致的输出形状。"""
    torch.set_num_threads(4)
    root = Path(os.environ["EW_ROOT"])
    asset = root / "assets/P061/tokenizer-e351c8d8-checkpoint125.safetensors"
    audio = root / "runs/W33/P058/20261229T102400Z-official.Rur4qk/sample.wav"
    run_example(Path(os.environ["EW_REPO"]), asset, audio)
    streaming, batch = measure("streaming_out.wav"), measure("roundtrip_out.wav")
    assert streaming == batch and streaming[:2] == (1, 24000) and streaming[2] > 24000
    result = json.dumps({"channels": streaming[0], "sample_rate": streaming[1], "samples": streaming[2]})
    Path("metrics.json").write_text(result + "\n")
    print(result)


if __name__ == "__main__":
    main()
