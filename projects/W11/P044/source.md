# P044 DINOv3 源码学习记录

课程锁定提交 `6876159a11b4df116f30f667f8c9888617df0751`，检查官方本地 Hub 的 ViT-S/16 分支。 [预训练后端示例](https://github.com/facebookresearch/dinov3/blob/6876159a11b4df116f30f667f8c9888617df0751/README.md#L167)

1. `dinov3_vits16` 定义输入补丁尺寸 16、维度 384、12 个注意力块及 4 个存储令牌。后端构造器在预训练模式严格装载参数，随机初始化路径执行 `init_weights`。 [构造入口](https://github.com/facebookresearch/dinov3/blob/6876159a11b4df116f30f667f8c9888617df0751/dinov3/hub/backbones.py#L199) · [初始化选择](https://github.com/facebookresearch/dinov3/blob/6876159a11b4df116f30f667f8c9888617df0751/dinov3/hub/backbones.py#L126)
2. `PatchEmbed.forward` 用 16 像素步幅的卷积切块。输入 `224×224` 对应 `14×14` 补丁，`223×224` 则只保留 `13×14` 个完整补丁。ViT 扁平化补丁并添加类令牌与存储令牌。 [补丁入口](https://github.com/facebookresearch/dinov3/blob/6876159a11b4df116f30f667f8c9888617df0751/dinov3/layers/patch_embed.py#L64) · [令牌准备](https://github.com/facebookresearch/dinov3/blob/6876159a11b4df116f30f667f8c9888617df0751/dinov3/models/vision_transformer.py#L190)
3. `forward_features_list` 按补丁网格构建二维旋转位置编码，经过各注意力块后导出类、存储、补丁三组归一化输出。向量相似度在特征空间计算。 [特征路径](https://github.com/facebookresearch/dinov3/blob/6876159a11b4df116f30f667f8c9888617df0751/dinov3/models/vision_transformer.py#L222)

上游 CI 在 Ubuntu 中执行 `ruff check dinov3`。课程用同一入口验证，并独立检查 CPU 令牌张量、有限值、同一输入余弦和非整补丁输入。 [上游 CI](https://github.com/facebookresearch/dinov3/blob/6876159a11b4df116f30f667f8c9888617df0751/.github/workflows/lint.yaml#L29) · [课程断言](run_case.py)
