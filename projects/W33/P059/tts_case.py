"""验证 Kokoro README 的英语合成接口、WAV 采样率与语速控制。"""

import json
import os
from pathlib import Path

from kokoro import KModel, KPipeline
import soundfile as sf
import torch


def synthesize(pipeline, voice, speed):
    """采集同一句输入在指定语速下生成的单声道 PCM。"""
    results = list(pipeline("The work cell is ready.", voice=voice, speed=speed))
    assert results and all(item.phonemes and item.audio is not None for item in results)
    return torch.cat([item.audio for item in results]).detach().cpu().numpy()


def main():
    """用官方权重在 CPU 生成文件并校验两种语速。"""
    torch.set_num_threads(4)
    torch.manual_seed(42)
    assets = Path(os.environ["EW_ROOT"]) / "assets/P059"
    model = KModel(repo_id="hexgrad/Kokoro-82M", config=str(assets / "config.json"),
                   model=str(assets / "kokoro-v1_0.pth")).eval()
    pipeline = KPipeline(lang_code="a", model=model, device="cpu", repo_id="hexgrad/Kokoro-82M")
    voice = torch.load(assets / "voices/af_heart.pt", map_location="cpu", weights_only=True)
    normal = synthesize(pipeline, voice, 1.0)
    fast = synthesize(pipeline, voice, 1.4)
    assert normal.ndim == 1 and normal.std() > 0 and 0 < len(fast) < len(normal)
    destination = Path(os.environ["EW_RUN_DIR"])
    sf.write(destination / "speech.wav", normal, 24000)
    info = sf.info(destination / "speech.wav")
    assert (info.channels, info.samplerate) == (1, 24000)
    output = json.dumps({"sample_rate": info.samplerate, "normal_samples": len(normal),
                         "fast_samples": len(fast), "duration_s": info.duration})
    (destination / "metrics.json").write_text(output + "\n")
    print(output)


if __name__ == "__main__":
    main()
