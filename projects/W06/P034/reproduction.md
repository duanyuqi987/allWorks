# P034 SAM 3 官方案例状态

官方图像示例需要 Python 3.12+、PyTorch 2.7+、CUDA 12.6+ 对应的 GPU 环境以及获得授权的 SAM 3 权重。主机有可用的 3.12 解释器，GPU 探针退出码为 9，检查时没有可用驱动模块。模型访问尚未验明。[官方安装和案例](https://github.com/facebookresearch/sam3/blob/8a0d491a3db545df8ef4a72893a01dbb5de8a33d/README.md#installation) · [GPU 探针](../../../runs/W06/P034/20261229T100156Z-env.va45zR/stderr.log)

待驱动探针成功且确认模型访问后，使用同一提交创建独立环境，从 build_sam3_image_model → Sam3Processor.set_image → set_text_prompt 复跑官方图像样例。验收输出框是否落在原图坐标系、掩膜是否与原图尺寸一致，并增加无候选和先提交提示的错误用例。当前没有分割推理、GPU 测试或实测 IoU。

## 2026-12-30 工作站复查

识别到 RTX 5080（PCI 10de:2c02）。活动内核 6.8.0-149-generic 未绑定 NVIDIA 模块，nvidia-smi 退出 9。NoNewPrivs=1 阻止本会话提权，驱动尚未安装。
Ubuntu 推荐的 620 Open DKMS 依赖模拟通过，当前活动内核配套的预编译模块存在依赖冲突。模型、数据和上游源码入口见同目录的源码导读。[完整排查及原始证据](../../../reports/nvidia-driver-20261230.md) · [GPU 验收清单](../../../reports/gpu-prerequisites.md)

官方图像提示到掩膜仍待运行。同环境 CUDA 张量和许可权重都可用后，核对图像输出尺寸、掩膜数量及无匹配提示。

## 驱动恢复后重新核验

Python 3.12.13 和 PyTorch `2.8.0+cu128` 在 RTX 5080 上成功执行 CUDA 张量运算，128 个元素加一后求和为 256。匿名访问上游链接所指的 SAM 3 权重返回 HTTP 401。当前官方图像案例仍需此模型的已授权访问，尚无分割推理结果。 [CUDA 探针](../../../runs/W06/P034/20261230T064735Z-env.f7ESFf/stdout.log) · [权重响应](../../../runs/W06/P034/20261230T064735Z-official.goPHXE/stdout.log)
