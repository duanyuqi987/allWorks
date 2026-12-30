# W11 P044 逐仓验收

提交 `6876159a11b4df116f30f667f8c9888617df0751`。 [上游仓库](https://github.com/facebookresearch/dinov3)

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W11/P044/checkout.json) |
| 环境 | 通过 | [pip-freeze.txt](../../../runs/W11/P044/20261230T014144Z-env.f8atiW/pip-freeze.txt) · [exit-code.txt](../../../runs/W11/P044/20261230T014144Z-env.f8atiW/exit-code.txt) |
| 源码分析 | 通过 | [source.md](../../../projects/W11/P044/source.md) |
| 官方案例 | 受阻 | [stdout.log](../../../runs/W11/P044/20261230T013546Z-env.3Vtf9a/stdout.log) · [exit-code.txt](../../../runs/W11/P044/20261230T013546Z-env.3Vtf9a/exit-code.txt) |
| 上游测试 | 失败 | [stdout.log](../../../runs/W11/P044/20261230T014007Z-upstream-test.H8C7zO/stdout.log) · [stdout.log](../../../runs/W11/P044/20261230T014350Z-upstream-test.JgsDif/stdout.log) |
| 课程自动化 | 通过 | [metrics.json](../../../runs/W11/P044/20261230T014446Z-contract.KI9qxW/metrics.json) · [exit-code.txt](../../../runs/W11/P044/20261230T014446Z-contract.KI9qxW/exit-code.txt) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md) · [环境和输入锁](lock.json)

- P044 CPU ViT-S/16 随机初始化对照通过，224×224 输出每图 196 个补丁，单通道被拒绝。Ruff 整库 4 处既有问题，限定检查通过。
- P044 Meta 官方预训练 ViT-S/16 权重匿名请求 HTTP 401，需要已获授权的原版 PyTorch 权重。
