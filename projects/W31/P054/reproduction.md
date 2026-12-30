# P054 sherpa-onnx Whisper tiny.en 复现

使用项目官方公开的 Whisper tiny.en INT8 ONNX 示例包和同包英语测试 WAV。代码采用 Apache 2.0，Whisper 原实现和模型为 MIT。音频包内附文本参考，资产与摘要保存在课程目录。 [官方样例及模型下载地址](https://github.com/k2-fsa/sherpa-onnx/blob/4d40f91e0ddedf4bc7937aee5a2ca5862785a745/python-api-examples/offline-whisper-decode-files.py#L1) · [Whisper 许可](https://github.com/openai/whisper/blob/main/LICENSE)

~~~bash
cd /media/ps/lanyuebot/ThirdWorks/allWorks
bash projects/W31/P054/verify.sh
bash projects/W31/P054/verify.sh upstream-test
bash projects/W31/P054/verify.sh contract
~~~

原始官方脚本完成 6.625 s 样本转录，18 个参考词无误，上游测试验证关闭时间戳时不会输出时间标记。8 kHz 边界样本实际重采样到 16 kHz，11 个参考词有一个专有名词替换，WER 为 9.09%。10% 阈值用于观察本样本重采样能否得到可比文本。中文流式 partial/final 是此课程的后续应用实验。 [部署命令](../../../runs/W31/P054/20261230T013458Z-env.La7pvN/argv.sh) · [输入摘要](../../../runs/W31/P054/20261230T013838Z-official.SDtCJS/inputs.sha256)

## 本次验收证据

| 阶段 | 命令 | 输出 | 退出码 |
| --- | --- | --- | --- |
| 环境 | [命令](../../../runs/W31/P054/20261230T013458Z-env.La7pvN/argv.sh) | [输出](../../../runs/W31/P054/20261230T013458Z-env.La7pvN/pip-freeze.txt) | [退出码](../../../runs/W31/P054/20261230T013458Z-env.La7pvN/exit-code.txt) |
| 官方案例 | [命令](../../../runs/W31/P054/20261230T013838Z-official.SDtCJS/argv.sh) | [输出](../../../runs/W31/P054/20261230T013838Z-official.SDtCJS/stdout.log) | [退出码](../../../runs/W31/P054/20261230T013838Z-official.SDtCJS/exit-code.txt) |
| 上游测试 | [命令](../../../runs/W31/P054/20261230T013839Z-upstream-test.z4sP5z/argv.sh) | [输出](../../../runs/W31/P054/20261230T013839Z-upstream-test.z4sP5z/stdout.log) | [退出码](../../../runs/W31/P054/20261230T013839Z-upstream-test.z4sP5z/exit-code.txt) |
| 课程断言 | [命令](../../../runs/W31/P054/20261230T014009Z-contract.IdqUcR/argv.sh) | [输出](../../../runs/W31/P054/20261230T014009Z-contract.IdqUcR/metrics.json) | [退出码](../../../runs/W31/P054/20261230T014009Z-contract.IdqUcR/exit-code.txt) |
