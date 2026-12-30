# P061 Moshi Mimi CPU 流式复现

原样例把设备作为第二个位置参数传入，而锁定的 get_mimi 将第二参数解释为配置字典。课程包装器把设备改为显式 device 参数，并将预览文件映射到课程自己的 Piper 合成语音。使用官方 safetensors，权重卡标注 CC BY 4.0。 [模型卡](https://huggingface.co/kyutai/moshiko-pytorch-bf16/tree/2bfc9ae6e89079a5cc7ed2a68436010d91a3d289) · [原样例](https://github.com/kyutai-labs/moshi/blob/e6a55d2722a65870ef52a6c9f6ecfc0e90f38362/scripts/mimi_streaming_test.py#L41)

~~~bash
cd /media/ps/lanyuebot/ThirdWorks/allWorks
bash projects/W35/P061/verify.sh
bash projects/W35/P061/verify.sh upstream-test
bash projects/W35/P061/verify.sh contract
~~~

55 个编码帧，编码形状为 1×8×55。流式和批量解码均输出 105600 样本、24 kHz 单声道，另一独立运行复现相同指标。上游流式卷积 8 个用例通过。Moshi 7B 的双工对话属于完整模型应用，需要另跑。 [首轮失败](../../../runs/W35/P061/20261230T015314Z-official.yl44AP/stderr.log) · [资产摘要](../../../runs/W35/P061/20261230T015634Z-official.z4GjH5/inputs.sha256)

## 本次验收证据

| 阶段 | 命令 | 输出 | 退出码 |
| --- | --- | --- | --- |
| 环境 | [命令](../../../runs/W35/P061/20261230T014642Z-env.IeveYh/argv.sh) | [输出](../../../runs/W35/P061/20261230T014642Z-env.IeveYh/python.txt) | [退出码](../../../runs/W35/P061/20261230T014642Z-env.IeveYh/exit-code.txt) |
| 官方案例 | [命令](../../../runs/W35/P061/20261230T015634Z-official.z4GjH5/argv.sh) | [输出](../../../runs/W35/P061/20261230T015634Z-official.z4GjH5/metrics.json) | [退出码](../../../runs/W35/P061/20261230T015634Z-official.z4GjH5/exit-code.txt) |
| 上游测试 | [命令](../../../runs/W35/P061/20261230T015317Z-upstream-test.5KS4pA/argv.sh) | [输出](../../../runs/W35/P061/20261230T015317Z-upstream-test.5KS4pA/stdout.log) | [退出码](../../../runs/W35/P061/20261230T015317Z-upstream-test.5KS4pA/exit-code.txt) |
| 课程断言 | [命令](../../../runs/W35/P061/20261230T015640Z-contract.V87sDP/argv.sh) | [输出](../../../runs/W35/P061/20261230T015640Z-contract.V87sDP/metrics.json) | [退出码](../../../runs/W35/P061/20261230T015640Z-contract.V87sDP/exit-code.txt) |
