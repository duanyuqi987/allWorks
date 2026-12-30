"""在 CPU 运行官方 PaddleOCR 双模型流水线并验证正常、空白输入。"""

import argparse
import json
import os
from pathlib import Path
import time

import numpy as np
from paddleocr import PaddleOCR


MODELS = ("PP-OCRv6_tiny_det", "PP-OCRv6_tiny_rec")


def create_ocr(assets):
    """使用发布方的本地检测、识别权重，关闭额外模型。"""
    detection, recognition = MODELS
    return PaddleOCR(
        text_detection_model_name=detection,
        text_detection_model_dir=str(assets / f"{detection}_infer"),
        text_recognition_model_name=recognition,
        text_recognition_model_dir=str(assets / f"{recognition}_infer"),
        use_doc_orientation_classify=False,
        use_doc_unwarping=False,
        use_textline_orientation=False,
        engine="paddle", device="cpu", cpu_threads=4, enable_mkldnn=False,
    )


def verify_public_card(ocr, image):
    """只记录通用票面字段和统计量，保留检测与识别契约断言。"""
    started = time.monotonic()
    result, = ocr.predict(str(image))
    record = result.json["res"]
    scores = np.asarray(record["rec_scores"])
    texts = record["rec_texts"]
    assert len(texts) >= 10 and len(texts) == len(scores) == len(record["rec_polys"])
    assert np.isfinite(scores).all() and ((0 <= scores) & (scores <= 1)).all()
    assert all(np.asarray(box).shape == (4, 2) for box in record["rec_polys"])
    labels = ("登机牌", "BOARDING", "FLIGHT", "GATE")
    contents = " ".join(texts).upper()
    recognized = [label for label in labels if label in contents]
    assert len(recognized) >= 2, f"expected known non-identifying labels, observed {recognized}"
    return {"text_regions": len(texts), "recognized_labels": recognized,
            "mean_confidence": float(scores.mean()), "p95_confidence": float(np.percentile(scores, 95)),
            "inference_seconds": round(time.monotonic() - started, 3)}


def check_blank_image(ocr):
    """确认没有文字的图像不会产生识别区域。"""
    blank = np.full((400, 600, 3), 255, dtype=np.uint8)
    result, = ocr.predict(blank)
    texts = result.json["res"]["rec_texts"]
    assert len(texts) == 0, "unexpected text regions in a blank image"
    return len(texts)


def main():
    """保存票面公开字段检测数量、分数与空白图结果。"""
    parser = argparse.ArgumentParser()
    parser.add_argument("phase", choices=("official", "contract"))
    args = parser.parse_args()
    assets = Path(os.environ["EW_ROOT"], "assets/P074")
    model = create_ocr(assets)
    report = verify_public_card(model, assets / "general_ocr_002.png")
    if args.phase == "contract":
        report["blank_regions"] = check_blank_image(model)
    report.update(device="cpu", model_names=MODELS, cpu_threads=4)
    content = json.dumps(report, ensure_ascii=False, indent=2)
    Path(os.environ["EW_RUN_DIR"], "metrics.json").write_text(content + "\n")
    print(content)


if __name__ == "__main__":
    main()
