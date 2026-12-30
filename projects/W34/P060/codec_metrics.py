"""校验官方编解码文件的采样率、码流形状和时长。"""

import json
import os
from pathlib import Path
import sys

import numpy as np
import soundfile


def main():
    """确认重建输出有效，独立解码应恢复相同 PCM。"""
    run = Path(os.environ["EW_RUN_DIR"])
    original = soundfile.info(sys.argv[1])
    waveform, rate = soundfile.read(run / "restored.wav")
    codes = np.load(run / "restored.npy", allow_pickle=False)
    assert waveform.ndim == 1 and rate > 0 and np.max(np.abs(waveform)) > 0.01
    assert np.isfinite(waveform).all() and abs(len(waveform) / rate - original.duration) < 0.1
    assert codes.ndim == 2 and min(codes.shape) > 0 and np.issubdtype(codes.dtype, np.integer)
    metrics = {"rate_hz": rate, "samples": len(waveform), "code_shape": list(codes.shape)}
    if sys.argv[2] == "contract":
        decoded, decode_rate = soundfile.read(run / "decoded.wav")
        assert decode_rate == rate and np.array_equal(waveform, decoded)
        metrics["identical_decode"] = True
    output = json.dumps(metrics)
    (run / "metrics.json").write_text(output + "\n")
    print(output)


if __name__ == "__main__":
    main()
