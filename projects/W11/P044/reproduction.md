# P044 DINOv3 官方模型与 CPU 复跑

环境已在 Ubuntu 22.04.5 本机通过独立部署。系统 Python 3.10.12、PyTorch 2.7.1+cpu 和官方 Hub 入口可用。本地 Hub 同时导入分割分支，因此安装了上游要求列出的 torchmetrics 等辅助依赖。 [依赖记录](../../../runs/W11/P044/20261230T014144Z-env.f8atiW/pip-freeze.txt)

## 官方预训练用例

Meta 的 ViT-S/16 预训练权重需要访问授权。该固定发行版的匿名请求返回 HTTP 401，本轮预训练复现保留为受阻。取得官方 PyTorch 权重后，复跑入口会记录输入摘要并调用同一上游模型。 [官方权重申请说明](https://github.com/facebookresearch/dinov3/blob/6876159a11b4df116f30f667f8c9888617df0751/README.md#L42) · [DINOv3 许可](https://github.com/facebookresearch/dinov3/blob/6876159a11b4df116f30f667f8c9888617df0751/LICENSE.md) · [权重请求日志](../../../runs/W11/P044/20261230T013546Z-env.3Vtf9a/stdout.log)

~~~bash
cd /media/ps/lanyuebot/ThirdWorks/allWorks
bash projects/W11/P044/verify.sh official /absolute/path/to/authorized/dinov3_vits16.pth
~~~

## 本机已测对照

~~~bash
cd /media/ps/lanyuebot/ThirdWorks/allWorks
bash tools/run-check.sh W11 P044 env 360 -- bash "$PWD/projects/W11/P044/deploy.sh"
bash projects/W11/P044/verify.sh contract
~~~

随机初始化对照使用种子 42，运行了本地 ViT-S/16。2 张 224×224 的合成输入导出 [2,384] 类令牌和 [2,196,384] 补丁特征，非对齐高度 223 实测保留 182 个补丁，单通道输入触发卷积通道检查。不同合成输入的余弦约 0.99999994，预训练特征回归继续等待正式权重。

上游整库 Ruff 检查退出 1，共 4 处现有问题，涉及歧义变量、未使用导入和类型比较。限定在本实验的后端、ViT 主体和补丁嵌入文件，Ruff 通过。 [整库检查](../../../runs/W11/P044/20261230T014007Z-upstream-test.H8C7zO/stdout.log) · [限定检查](../../../runs/W11/P044/20261230T014350Z-upstream-test.JgsDif/stdout.log)

[CPU 对照原始指标](../../../runs/W11/P044/20261230T014446Z-contract.KI9qxW/metrics.json)
