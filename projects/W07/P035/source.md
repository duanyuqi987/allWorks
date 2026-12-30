# P035 Grounded SAM 2 源码学习记录

提交 b7a9c29f196edff0eb54dbe14588d7ae5e3dde28。采用本地 Grounding DINO 和 SAM2.1 Hiera Tiny，沿用 vendored SAM 2 与 Grounding DINO 的接口。

1. grounded_sam2_local_demo.py 先用 DINO 得到归一化 cxcywh，再按输入宽高转到原图像素 xyxy，以该框调用 SAM 2 的图像预测器。分割路径接收原图 RGB 与像素提示，后处理还原到原图尺寸，保存为 COCO RLE。[官方组合调用](https://github.com/IDEA-Research/Grounded-SAM-2/blob/b7a9c29f196edff0eb54dbe14588d7ae5e3dde28/grounded_sam2_local_demo.py#L51) · [图像预测器](https://github.com/IDEA-Research/Grounded-SAM-2/blob/b7a9c29f196edff0eb54dbe14588d7ae5e3dde28/sam2/sam2_image_predictor.py#L237)
2. SAM2VideoPredictor 初始化可留在 CPU 的视频和跟踪状态，再以首帧框和显式对象 ID 建立条件掩膜。后续逐帧传播使用之前的条件输出和记忆，返回当前帧索引、对象列表及掩膜 logits。[状态初始化](https://github.com/IDEA-Research/Grounded-SAM-2/blob/b7a9c29f196edff0eb54dbe14588d7ae5e3dde28/sam2/sam2_video_predictor.py#L44) · [跟踪传播](https://github.com/IDEA-Research/Grounded-SAM-2/blob/b7a9c29f196edff0eb54dbe14588d7ae5e3dde28/sam2/sam2_video_predictor.py#L675)
3. 提示先除以原图宽高，再乘模型分辨率。课程核对非方形图像的像素提示、RLE 解码和对象跨帧一致性。当前 CPU 推理日志确认可选的 SAM2 CUDA 连通域后处理未加载。[坐标与掩膜后处理](https://github.com/IDEA-Research/Grounded-SAM-2/blob/b7a9c29f196edff0eb54dbe14588d7ae5e3dde28/sam2/utils/transforms.py#L46)
