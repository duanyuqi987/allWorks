# P023 HumanoidBench H1 仿真复现

在 Ubuntu 22.04.5 上使用 MuJoCo 3.1.6、Gymnasium 0.29.1 和 Mesa EGL 软件渲染，执行上游 h1hand-walk-v0 随机动作示例。将官方脚本的预览交给离屏适配器，保持其环境、随机动作与渲染代码，处理 32 帧后结束进程。

~~~bash
cd /media/ps/lanyuebot/ThirdWorks/allWorks
bash projects/W16/P023/verify.sh
bash projects/W16/P023/verify.sh upstream-test
bash projects/W16/P023/verify.sh contract
~~~

上游原版环境观察维度 151、动作维度 61，32 帧通过。固定种子 42 的两次独立仿真各执行 32 步，回报和为 4.1403474468，离屏画面为 256×256，限定 2 步的环境按预期触发截断。训练和步态质量另有验收入口。

[官方随机动作说明](https://github.com/carlosferrazza/humanoid-bench/blob/cb1189039151c8aadaaa987b442da54383c87fab/README.md#L86) · [原版输出](../../../runs/W16/P023/20261229T103941Z-upstream-test.S9Gq0Y/stdout.log) · [指标](../../../runs/W16/P023/20261229T103937Z-official.d2f5MJ/metrics.json) · [离屏画面](../../../runs/W16/P023/20261229T103937Z-official.d2f5MJ/frame.png) · [独立复跑](../../../runs/W16/P023/20261229T103949Z-contract.72gDnQ/metrics.json)
