"""通过官方 Nano 的本地加载入口生成有固定种子的合成语音。"""

import json
import os
from pathlib import Path
import sys

import torch
import torchaudio
from chatterbox.tts_turbo import ChatterboxTurboTTS


def save_sample(model, text, path):
    """生成并保存上游默认音色的单声道 PCM，确认波形有效。"""
    torch.manual_seed(1201)
    wave = model.generate(text)
    assert wave.ndim == 2 and wave.size(0) == 1
    assert torch.isfinite(wave).all() and wave.abs().max().item() > 0.01
    assert 0.25 < wave.size(-1) / model.sr < 40
    torchaudio.save(str(path), wave, model.sr)
    return wave.size(-1)


def main():
    """分别记录示例音频和独立文本样例的采样指标。"""
    model = ChatterboxTurboTTS.from_local(Path(os.environ["EW_ROOT"]) / "assets/P057", device="cpu", nano=True)
    text = "Oh, that's hilarious! [chuckle] We have a new model in store."
    if sys.argv[1] == "contract":
        text = "The local calibration fixture is ready."
    path = Path(os.environ["EW_RUN_DIR"])
    frames = save_sample(model, text, path / "sample.wav")
    assert model.sr == 24000
    output = json.dumps({"sample_rate_hz": model.sr, "frames": frames, "seconds": frames / model.sr})
    (path / "metrics.json").write_text(output + "\n")
    print(output)


if __name__ == "__main__":
    main()
