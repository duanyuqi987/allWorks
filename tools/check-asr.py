#!/usr/bin/python3
"""验证官方 JFK 语音样例的时间标记和词错误率。"""

import json
from pathlib import Path
import re
import sys


REFERENCE = ("and so my fellow americans ask not what your country can do for you "
             "ask what you can do for your country")


def words(text):
    """折叠大小写和标点，保留英文词序。"""
    return re.findall(r"[a-z]+(?:'[a-z]+)?", text.lower())


def distance(reference, hypothesis):
    """按单位插入、删除和替换计算词级编辑距离。"""
    row = list(range(len(hypothesis) + 1))
    for index, expected in enumerate(reference, 1):
        next_row = [index]
        for position, actual in enumerate(hypothesis, 1):
            next_row.append(min(next_row[-1] + 1, row[position] + 1,
                                row[position - 1] + (expected != actual)))
        row = next_row
    return row[-1]


def read_segments(file):
    """把 Whisper CLI 两种实测 JSON 结构统一为秒与文本。"""
    raw = json.loads(file.read_text())
    if "segments" in raw:
        return [(item["start"], item["end"], item["text"]) for item in raw["segments"]]
    return [(item["offsets"]["from"] / 1000, item["offsets"]["to"] / 1000, item["text"])
            for item in raw["transcription"]]


def check(file):
    """用已知 11 秒样本校验真实输出，遇到超界或空输出直接失败。"""
    segments = read_segments(file)
    previous = 0.
    for start, end, _ in segments:
        if not 0 <= previous <= start <= end <= 11.01:
            raise ValueError(f"invalid timestamp {start}, {end}")
        previous = end
    reference = words(REFERENCE)
    hypothesis = words(" ".join(text for _, _, text in segments))
    error = distance(reference, hypothesis) / len(reference)
    if not hypothesis or error > 0.25:
        raise ValueError(f"word error rate {error:.4f}, segments={len(segments)}")
    print(json.dumps({"segments": len(segments), "wer": error, "last_end_s": previous,
                      "reference_words": len(reference)}))


if __name__ == "__main__":
    check(Path(sys.argv[1]))
