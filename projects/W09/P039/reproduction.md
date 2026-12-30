# P039 FoundationStereo 环境和复现

## 2026-12-30 工作站复查

识别到 RTX 5080（PCI 10de:2c02）。活动内核 6.8.0-149-generic 未绑定 NVIDIA 模块，nvidia-smi 退出 9。NoNewPrivs=1 阻止本会话提权，驱动尚未安装。
Ubuntu 推荐的 620 Open DKMS 依赖模拟通过，当前活动内核配套的预编译模块存在依赖冲突。模型、数据和上游源码入口见同目录的源码导读。[完整排查及原始证据](../../../reports/nvidia-driver-20261230.md) · [GPU 验收清单](../../../reports/gpu-prerequisites.md)

## 驱动恢复后的 CUDA 实跑

作者公开的 ViT-S `11-33-40` 检查点为 787,711,942 字节，完成分段续传和完整 SHA-256 核验。使用 RTX 5080、PyTorch `2.7.0+cu128`、Torch Hub 中固定的 DINOv2 提交 `7764ea0f912e53c92e82eb78a2a1631e92725fc8`。输入为固定仓库附带的左右图及相机参数。 [作者发布入口](https://github.com/NVlabs/FoundationStereo/blob/6e8806816b533e4d13ddbb95ffa907b797060a62/readme.md#L60) · [检查点核验](../../../runs/W09/P039/20261230T064023Z-build.TfDoJI/assets.sha256)

原版入口在半分辨率、16 次细化迭代下生成 `270×480` 米制深度。0.1–10 m 有效像素占比 90.64%，保存 117,465 个点。有效深度中位数 0.5064 m，第 5 到第 95 百分位为 0.3772–0.9299 m。独立复跑中有效区域完全一致，深度最大绝对差为 0，点云 z 坐标与对应像素深度逐点一致。 [首次推理](../../../runs/W09/P039/20261230T071050Z-official.egeFsX/metrics.json) · [独立复跑](../../../runs/W09/P039/20261230T071150Z-contract.kJEx1m/metrics.json)

本机运行适配取消末尾 GUI，并跳过会被完整模型检查点覆盖的 EdgeNeXt 初始化权重二次拉取。实际检查点按原入口严格载入模型权重。PyTorch 使用 `weights_only`，为已核验检查点放行其用到的 OmegaConf 配置对象与 NumPy 标量元数据。固定提交未发现独立测试目录，课程断言检查重跑与米制点云。

~~~bash
P039_CHECKPOINT_ONLY=1 bash projects/W09/P039/verify.sh official
P039_CHECKPOINT_ONLY=1 bash projects/W09/P039/verify.sh contract \
    "$PWD/runs/W09/P039/20261230T071050Z-official.egeFsX"
~~~

## 本次验收证据

| 阶段 | 命令 | 输出 | 退出码 |
| --- | --- | --- | --- |
| 环境 | [命令](../../../runs/W09/P039/20261230T065311Z-build.hOWRlh/argv.sh) | [输出](../../../runs/W09/P039/20261230T065311Z-build.hOWRlh/pip-freeze.txt) | [退出码](../../../runs/W09/P039/20261230T065311Z-build.hOWRlh/exit-code.txt) |
| 官方案例 | [命令](../../../runs/W09/P039/20261230T071050Z-official.egeFsX/argv.sh) | [输出](../../../runs/W09/P039/20261230T071050Z-official.egeFsX/metrics.json) | [退出码](../../../runs/W09/P039/20261230T071050Z-official.egeFsX/exit-code.txt) |
| 课程断言 | [命令](../../../runs/W09/P039/20261230T071150Z-contract.kJEx1m/argv.sh) | [输出](../../../runs/W09/P039/20261230T071150Z-contract.kJEx1m/metrics.json) | [退出码](../../../runs/W09/P039/20261230T071150Z-contract.kJEx1m/exit-code.txt) |
