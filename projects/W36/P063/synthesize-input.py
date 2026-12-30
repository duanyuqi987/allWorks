"""生成独立的合成英语算术提问，供本地语音回环验证。"""

import os
from pathlib import Path

import numpy as np
import soundfile as sf
import torch
from kokoro import KModel, KPipeline


if __name__ == "__main__":
    torch.set_num_threads(3)
    root = Path(os.environ["EW_ROOT"])
    weights = root / "assets/P059"
    output = root / "assets/P063/arithmetic-question.wav"
    model = KModel(repo_id="hexgrad/Kokoro-82M", config=str(weights / "config.json"),
                   model=str(weights / "kokoro-v1_0.pth")).eval()
    voice = torch.load(weights / "voices/af_heart.pt", map_location="cpu", weights_only=True)
    synth = KPipeline(lang_code="a", model=model, device="cpu", repo_id="hexgrad/Kokoro-82M")
    outputs = list(synth("What is two plus three?", voice=voice))
    waveform = np.concatenate([result.audio.detach().cpu().numpy() for result in outputs])
    assert waveform.ndim == 1 and np.isfinite(waveform).all() and np.std(waveform) > 0
    sf.write(output, waveform, 24000, format="WAV", subtype="PCM_16")
    print(f"{output.name}: 24000 Hz, {len(waveform)} samples")
