# P049 openWakeWord 官方 WAV 复现

独立 Python 3.10 环境从固定源码安装，以 ONNXRuntime CPU 跑 README 的 predict_clip 接口。采用上游 Alexa WAV，记录模型与音频 SHA-256。官方预训练权重为 CC BY-NC-SA 4.0，本轮只用于本地课程。 [上游用法及许可](https://github.com/dscripka/openWakeWord/blob/368c03716d1e92591906a84949bc477f3a834455/README.md#L48)

~~~bash
cd /media/ps/lanyuebot/ThirdWorks/allWorks
bash tools/run-check.sh W29 P049 env 240 -- bash "$PWD/tools/deploy-source-python.sh" /usr/bin/python3 . pytest==8.3.5 numpy==1.26.4
bash projects/W29/P049/verify.sh build
bash projects/W29/P049/verify.sh
bash projects/W29/P049/verify.sh upstream-test
bash projects/W29/P049/verify.sh contract
~~~

32 个输出帧，唤醒峰值约 1.0。静音峰值在两轮分别约 0.000036 和 0.000051，均低于 0.5 预设阈值。上游选定两项测试通过。短样本用于验证唤醒接口及分块，不用于估计长时误触发率。 [资产摘要](../../../runs/W29/P049/20261230T013303Z-build.EgVAr3/models.sha256)

## 本次验收证据

| 阶段 | 命令 | 输出 | 退出码 |
| --- | --- | --- | --- |
| 环境 | [命令](../../../runs/W29/P049/20261230T013303Z-build.EgVAr3/argv.sh) | [输出](../../../runs/W29/P049/20261230T013303Z-build.EgVAr3/pip-freeze.txt) | [退出码](../../../runs/W29/P049/20261230T013303Z-build.EgVAr3/exit-code.txt) |
| 官方案例 | [命令](../../../runs/W29/P049/20261230T013526Z-official.GhnmtU/argv.sh) | [输出](../../../runs/W29/P049/20261230T013526Z-official.GhnmtU/metrics.json) | [退出码](../../../runs/W29/P049/20261230T013526Z-official.GhnmtU/exit-code.txt) |
| 上游测试 | [命令](../../../runs/W29/P049/20261230T013527Z-upstream-test.qN4zva/argv.sh) | [输出](../../../runs/W29/P049/20261230T013527Z-upstream-test.qN4zva/stdout.log) | [退出码](../../../runs/W29/P049/20261230T013527Z-upstream-test.qN4zva/exit-code.txt) |
| 课程断言 | [命令](../../../runs/W29/P049/20261230T013529Z-contract.M6hZRi/argv.sh) | [输出](../../../runs/W29/P049/20261230T013529Z-contract.M6hZRi/metrics.json) | [退出码](../../../runs/W29/P049/20261230T013529Z-contract.M6hZRi/exit-code.txt) |
