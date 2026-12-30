# P059 Kokoro 英语 TTS 复现

在独立 Python 3.10、PyTorch 2.7.1+cpu 环境，用官方 KPipeline 和 `af_heart` 合成一段工位提示。权重固定到 Hugging Face 上游提交 `f3ff3571791e39611d31c381e3a41a3af07b4987`。 [官方用法](https://github.com/hexgrad/kokoro/blob/dfb907a02bba8152ca444717ca5d78747ccb4bec/README.md#L7) · [模型与许可](https://huggingface.co/hexgrad/Kokoro-82M/tree/f3ff3571791e39611d31c381e3a41a3af07b4987)

~~~bash
cd /media/ps/lanyuebot/ThirdWorks/allWorks
bash projects/W33/P059/verify.sh
bash projects/W33/P059/verify.sh contract
bash projects/W33/P059/verify-compat.sh
~~~

原版默认 TTS 成功输出 24000 Hz 单声道，常速 45000 样本、时长 1.875 s，1.4 倍语速为 28800 样本。原版可选 CustomSTFT 的测试有 2 项失败，一项为波形误差、一项为 15872 个样本未达 16000。课程在一次性副本验证补丁后，原版测试文件的 4 项均通过。 [原版失败证据](../../../runs/W33/P059/20261230T015006Z-upstream-test.FDfuLb/stdout.log) · [合成音频](../../../runs/W33/P059/20261230T014956Z-official.7YTUJg/speech.wav) · [输入摘要](../../../runs/W33/P059/20261230T014956Z-official.7YTUJg/inputs.sha256)

## 本次验收证据

| 阶段 | 命令 | 输出 | 退出码 |
| --- | --- | --- | --- |
| 环境 | [命令](../../../runs/W33/P059/20261230T014928Z-env.kD71pq/argv.sh) | [输出](../../../runs/W33/P059/20261230T014928Z-env.kD71pq/pip-freeze.txt) | [退出码](../../../runs/W33/P059/20261230T014928Z-env.kD71pq/exit-code.txt) |
| 官方案例 | [命令](../../../runs/W33/P059/20261230T014956Z-official.7YTUJg/argv.sh) | [输出](../../../runs/W33/P059/20261230T014956Z-official.7YTUJg/metrics.json) | [退出码](../../../runs/W33/P059/20261230T014956Z-official.7YTUJg/exit-code.txt) |
| 上游测试 | [命令](../../../runs/W33/P059/20261230T015522Z-upstream-test.BAwphf/argv.sh) | [输出](../../../runs/W33/P059/20261230T015522Z-upstream-test.BAwphf/stdout.log) | [退出码](../../../runs/W33/P059/20261230T015522Z-upstream-test.BAwphf/exit-code.txt) |
| 课程断言 | [命令](../../../runs/W33/P059/20261230T015011Z-contract.0xknZq/argv.sh) | [输出](../../../runs/W33/P059/20261230T015011Z-contract.0xknZq/metrics.json) | [退出码](../../../runs/W33/P059/20261230T015011Z-contract.0xknZq/exit-code.txt) |
