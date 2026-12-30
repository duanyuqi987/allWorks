# P041 MASt3R 源码学习记录

课程提交 `f5209afc300cec36239a7ac992263f36847bbba0` 将 DUSt3R 锁在 `3cc8c88c413bb9e34c41db0e0eef99c2ee010b12`，DUSt3R 将 CroCo 锁在 `d7de0705845239092414480bd829228723bf20de`。公式与样例数据路径以三处检出版本为准。 [官方双图样例](https://github.com/naver/mast3r/blob/f5209afc300cec36239a7ac992263f36847bbba0/README.md#L238)

1. `load_images` 缩放到以 512 为长边的模型输入约定，中心裁剪到补丁对齐尺寸。将两个字典组合成图像对后传给 `inference`，按批次调用模型并将输出整理回 CPU。 [官方输入](https://github.com/naver/dust3r/blob/3cc8c88c413bb9e34c41db0e0eef99c2ee010b12/dust3r/utils/image.py#L74) · [推理入口](https://github.com/naver/dust3r/blob/3cc8c88c413bb9e34c41db0e0eef99c2ee010b12/dust3r/inference.py#L56)
2. `AsymmetricMASt3R` 沿用双视图编码器和解码器，替换输出头。Cat-MLP+DPT 头给每个像素输出点图、描述子、几何置信度和可选描述子置信度。`reg_desc` 对描述子在通道方向做归一化。 [模型](https://github.com/naver/mast3r/blob/f5209afc300cec36239a7ac992263f36847bbba0/mast3r/model.py#L39) · [输出归一化](https://github.com/naver/mast3r/blob/f5209afc300cec36239a7ac992263f36847bbba0/mast3r/catmlp_dpt_head.py#L19)
3. `fast_reciprocal_NNs` 按网格找初始点，反复查询两张图的互近邻，只合并已收敛的对应。官方样例以点积作相似度，最后舍弃边界 3 像素内的点，保留图像裁剪后的 `(x, y)` 像素坐标。 [互近邻实现](https://github.com/naver/mast3r/blob/f5209afc300cec36239a7ac992263f36847bbba0/mast3r/fast_nn.py#L109) · [边缘筛选](https://github.com/naver/mast3r/blob/f5209afc300cec36239a7ac992263f36847bbba0/README.md#L274)

锁定主仓未见覆盖双图匹配的独立测试套件。课程重新运行 Chateau 实物样例，并用 16 个正交描述子逐个校验双向配对，检查未知距离配置能触发明确错误。 [课程断言](run_case.py)
