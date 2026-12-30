# P036 Grounding DINO 源码学习记录

提交 856dde20aee659246248e20734ef9ba5214f5e44，源码许可证 Apache-2.0。

1. 官方单图脚本用 RGB、短边 800 与最长边限制 1333 的预处理，解析 Swin-T 配置并载入权重。CPU 标志控制模型及输入所在设备。[图像与模型](https://github.com/IDEA-Research/GroundingDINO/blob/856dde20aee659246248e20734ef9ba5214f5e44/demo/inference_on_a_image.py#L58)
2. GroundingDINO.forward 同时处理图像多尺度特征和分词结果。输出查询对应每个文本位置的 logits，以及归一化的中心点加宽高。官方脚本用每个查询的最大分数过滤候选，再从超过文本阈值的位置恢复短语。[模型输出](https://github.com/IDEA-Research/GroundingDINO/blob/856dde20aee659246248e20734ef9ba5214f5e44/groundingdino/models/GroundingDINO/groundingdino.py#L227) · [短语过滤](https://github.com/IDEA-Research/GroundingDINO/blob/856dde20aee659246248e20734ef9ba5214f5e44/demo/inference_on_a_image.py#L84)
3. 多尺度可变形注意力按采样位置从特征图内插并求加权和。CPU 分支调用 PyTorch 实现，不依赖专用扩展，课程 1×1 单点断言确认中心采样保持向量值。[CPU 实现](https://github.com/IDEA-Research/GroundingDINO/blob/856dde20aee659246248e20734ef9ba5214f5e44/groundingdino/models/GroundingDINO/ms_deform_attn.py#L93) · [分支选择](https://github.com/IDEA-Research/GroundingDINO/blob/856dde20aee659246248e20734ef9ba5214f5e44/groundingdino/models/GroundingDINO/ms_deform_attn.py#L330)
4. 锁定提交里能找到 COCO AP 评估、交互笔记本及依赖 CUDA 的 Docker 示例。此次没有发现可独立收集的上游单元测试套件。候选阈值、归一化短语和真实 CPU 算子的断言都来自课程新增回归。[COCO 评估](https://github.com/IDEA-Research/GroundingDINO/blob/856dde20aee659246248e20734ef9ba5214f5e44/demo/test_ap_on_coco.py) · [Docker 示例](https://github.com/IDEA-Research/GroundingDINO/blob/856dde20aee659246248e20734ef9ba5214f5e44/docker_test.py)
