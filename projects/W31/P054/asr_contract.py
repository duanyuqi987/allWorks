"""验证官方 Whisper tiny.en 识别与输入采样率转换。"""

import json
import os
from pathlib import Path
import runpy

import sherpa_onnx
import soundfile as sf


SCORING = runpy.run_path(str(Path(os.environ["EW_ROOT"]) / "tools/check-asr.py"))


def recognize(engine, path, expected_rate):
    """经统一入口送入原始 WAV 采样率，并取已解码的文本。"""
    audio, rate = sf.read(path, dtype="float32")
    if expected_rate is not None:
        assert rate == expected_rate, rate
    assert audio.ndim == 1
    stream = engine.create_stream()
    stream.accept_waveform(rate, audio)
    engine.decode_stream(stream)
    return SCORING["words"](stream.result.text)


def main():
    """比对同个官方压缩包的 16 kHz 与 8 kHz 参考文本。"""
    model = Path(os.environ["EW_ROOT"]) / "assets/P054/sherpa-onnx-whisper-tiny.en"
    engine = sherpa_onnx.OfflineRecognizer.from_whisper(
        encoder=str(model / "tiny.en-encoder.int8.onnx"),
        decoder=str(model / "tiny.en-decoder.int8.onnx"),
        tokens=str(model / "tiny.en-tokens.txt"), provider="cpu",
    )
    wavs = model / "test_wavs"
    expected = dict(line.split(" ", 1) for line in (wavs / "trans.txt").read_text().splitlines() if line.strip())
    result = {}
    for filename, rate, limit in [("0.wav", 16000, 0.0), ("8k.wav", 8000, 0.10)]:
        observed = recognize(engine, wavs / filename, rate)
        reference = SCORING["words"](expected[filename])
        edits = SCORING["distance"](reference, observed)
        wer = edits / len(reference)
        assert wer <= limit, (wer, observed, reference)
        result[filename] = {"sample_rate": rate, "words": len(reference), "edits": edits, "wer": wer}
    output = json.dumps(result)
    print(output)
    (Path(os.environ["EW_RUN_DIR"]) / "metrics.json").write_text(output + "\n")


if __name__ == "__main__":
    main()
