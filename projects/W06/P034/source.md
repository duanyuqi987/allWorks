# P034 SAM 3 源码学习记录

提交 8a0d491a3db545df8ef4a72893a01dbb5de8a33d。该项目的实际许可证文件为 SAM License，权重访问由 Meta 在 Hugging Face 上管理。[源码条款](https://github.com/facebookresearch/sam3/blob/8a0d491a3db545df8ef4a72893a01dbb5de8a33d/LICENSE) · [权重入口](https://huggingface.co/facebook/sam3)

1. build_sam3_image_model 组装视觉和文本编码器、注意力、几何提示及掩膜解码模块，再加载对应权重。checkpoint 版本会影响构建配置和参数匹配。[模型构建](https://github.com/facebookresearch/sam3/blob/8a0d491a3db545df8ef4a72893a01dbb5de8a33d/sam3/model_builder.py#L573)
2. Sam3Processor.set_image 把输入整理为模型输入并缓存图像特征，set_text_prompt 替换文本特征、补齐几何提示，然后调用 grounding。先查询文本会显式触发缺图异常。[图像准备](https://github.com/facebookresearch/sam3/blob/8a0d491a3db545df8ef4a72893a01dbb5de8a33d/sam3/model/sam3_image_processor.py#L42) · [文本提示](https://github.com/facebookresearch/sam3/blob/8a0d491a3db545df8ef4a72893a01dbb5de8a33d/sam3/model/sam3_image_processor.py#L114)
3. grounding 的类别分数与存在性分数相乘后按阈值保留候选。框由归一化 cxcywh 转为原图像素 xyxy，掩膜插值到原图宽高再取 0.5 阈值。低置信候选可能得到长度为零的输出。[后处理](https://github.com/facebookresearch/sam3/blob/8a0d491a3db545df8ef4a72893a01dbb5de8a33d/sam3/model/sam3_image_processor.py#L184)
4. 上游 I/O 测试夹具覆盖扩展名分发和输入无法解码。GPU NMS 测试与图像实例分割是后续实跑入口，当前完成源码核对。[I/O 单测](https://github.com/facebookresearch/sam3/blob/8a0d491a3db545df8ef4a72893a01dbb5de8a33d/test/test_io_utils.py) · [GPU NMS 单测](https://github.com/facebookresearch/sam3/blob/8a0d491a3db545df8ef4a72893a01dbb5de8a33d/tests_gpu/nms/test_nms_gpu.py)
