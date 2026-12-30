"""使用上游 box prompt 路径追踪官方车辆视频前六帧。"""

import json
import os
from pathlib import Path
import sys
import time

import cv2
import torch
from torchvision.ops import box_convert

from grounding_dino.groundingdino.util.inference import load_image, load_model, predict
from sam2.build_sam import build_sam2_video_predictor
from official import arguments


def extract_frames(video, folder):
    """把固定长度的原始视频开头存为 SAM 2 能读取的 JPEG 序列。"""
    folder.mkdir()
    cap = cv2.VideoCapture(str(video))
    try:
        for frame_id in range(6):
            success, image = cap.read()
            if not success or not cv2.imwrite(str(folder / f"{frame_id:05d}.jpg"), image):
                raise RuntimeError(f"cannot extract input frame {frame_id}")
    finally:
        cap.release()


def first_box(config, frame):
    """以官方检测接口获取首帧最高分车框，转换到原始 xyxy 像素。"""
    model = load_model(config["GROUNDING_DINO_CONFIG"],
                       config["GROUNDING_DINO_CHECKPOINT"], device="cpu")
    raw, image = load_image(str(frame))
    boxes, scores, _labels = predict(model, image, caption="car.", box_threshold=0.3,
                                     text_threshold=0.25, device="cpu")
    if scores.numel() == 0:
        raise ValueError("no car box from the official first frame")
    h, w = raw.shape[:2]
    index = int(scores.argmax())
    corners = box_convert(boxes[index:index + 1] * boxes.new_tensor([w, h, w, h]), "cxcywh", "xyxy")
    return corners[0].numpy(), float(scores[index])


def main(source, assets):
    """用一个车框提示初始化对象，保存逐帧对象 ID 和掩膜面积。"""
    start = time.monotonic()
    torch.set_num_threads(6)
    torch.manual_seed(42)
    run = Path(os.environ["EW_RUN_DIR"])
    frames = run / "frames"
    extract_frames(source / "assets/tracking_car.mp4", frames)
    config = arguments(source, assets, run)
    box, score = first_box(config, frames / "00000.jpg")
    predictor = build_sam2_video_predictor(config["SAM2_MODEL_CONFIG"],
                                           config["SAM2_CHECKPOINT"], device="cpu")
    state = predictor.init_state(video_path=str(frames), offload_video_to_cpu=True,
                                 offload_state_to_cpu=True)
    predictor.add_new_points_or_box(state, frame_idx=0, obj_id=1, box=box)
    frame_results = []
    for index, ids, masks in predictor.propagate_in_video(state):
        areas = [int((mask > 0).sum()) for mask in masks]
        frame_results.append({"frame": int(index), "ids": list(ids), "areas_px": areas})
    metrics = {"initial_box_xyxy": box.tolist(), "first_score": score, "device": "cpu",
               "frames": frame_results, "seconds": time.monotonic() - start}
    (run / "tracking.json").write_text(json.dumps(metrics, indent=2) + "\n")
    print(json.dumps(metrics))


if __name__ == "__main__":
    main(Path(sys.argv[1]), Path(sys.argv[2]))
