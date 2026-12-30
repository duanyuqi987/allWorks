# P057 Chatterbox Nano 环境和复现

Ubuntu 22.04、Python 3.10、PyTorch 2.6 CPU，使用公开 Chatterbox Nano 同一权重快照 `71ccd1d0081b430592cea481f4307e764e07bc64` 和随包默认音色。权重、说话人条件及分词器的摘要均在[资产记录](../../../runs/W34/P057/20261230T023129Z-build.AfLYCW/assets.sha256)。环境首次从 Git 安装 Perth 时遭遇网络错误，复跑使用上游同一固定提交 `ff1c8ac55a976971245cdd53c18d6131ca00d993` 的公开归档。冻结清单保留本地依赖来源。

按照 `example_tts_nano.py` 选择 Nano、切换 CPU 并保留生成入口，改用官方的本地目录装载方法和短句。带副语言标签的样例输出 24000 Hz、98880 帧（4.12 秒），第二个课程短句输出 51840 帧（2.16 秒）。课程用例仅用内置音色，输入均为合成文本。原始上游测试 6 项通过。

```bash
bash projects/W34/P057/verify.sh official
bash projects/W34/P057/verify.sh upstream-test
bash projects/W34/P057/verify.sh contract
```

## 本次验收证据

| 阶段 | 命令 | 输出 | 退出码 |
| --- | --- | --- | --- |
| 环境 | [命令](../../../runs/W34/P057/20261230T023627Z-env.JnFJ1J/argv.sh) | [输出](../../../runs/W34/P057/20261230T023627Z-env.JnFJ1J/python.txt) | [退出码](../../../runs/W34/P057/20261230T023627Z-env.JnFJ1J/exit-code.txt) |
| 官方案例 | [命令](../../../runs/W34/P057/20261230T023927Z-official.jqAYCm/argv.sh) | [输出](../../../runs/W34/P057/20261230T023927Z-official.jqAYCm/metrics.json) | [退出码](../../../runs/W34/P057/20261230T023927Z-official.jqAYCm/exit-code.txt) |
| 上游测试 | [命令](../../../runs/W34/P057/20261230T023909Z-upstream-test.0XiF8I/argv.sh) | [输出](../../../runs/W34/P057/20261230T023909Z-upstream-test.0XiF8I/stderr.log) | [退出码](../../../runs/W34/P057/20261230T023909Z-upstream-test.0XiF8I/exit-code.txt) |
| 课程断言 | [命令](../../../runs/W34/P057/20261230T023953Z-contract.E4GD2P/argv.sh) | [输出](../../../runs/W34/P057/20261230T023953Z-contract.E4GD2P/metrics.json) | [退出码](../../../runs/W34/P057/20261230T023953Z-contract.E4GD2P/exit-code.txt) |
