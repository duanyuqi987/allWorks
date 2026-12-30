# P037 官方案例复现

官方 Small 图像双跑，浮点图为 1362×2048，相对深度范围约 0 到 10.128245，课程断言 2 项。

执行锁定源目录的 run.py，采用官方 Small viT-S 权重和示例 demo01.jpg，输入尺寸 518。抓取原版 min-max 可视化前的浮点阵列。
尺寸、有限值和非恒定预测通过，预处理验证非方形图像两维均符合 14 像素 patch 约束。项目未发现独立上游测试入口，保留追加的实际回归。相对深度以模型值输出。

~~~bash
cd /media/ps/lanyuebot/ThirdWorks/allWorks
bash projects/W08/P037/verify.sh
~~~

[环境清单](../../../runs/W08/P037/20261229T095904Z-env.ASOp1U/pip-freeze.txt) · [正式运行日志](../../../runs/W08/P037/20261229T100133Z-official.cHowwm/stdout.log) · [输入摘要](../../../runs/W08/P037/20261229T100133Z-official.cHowwm/inputs.sha256) · [课程测试](../../../runs/W08/P037/20261229T100137Z-contract.TZBKox/stderr.log) · [官方 Small 权重](https://huggingface.co/depth-anything/Depth-Anything-V2-Small/tree/03876f8651c73a60fe4c2c48294e09fcb6838fcf) · [原版灰度可视化](../../../runs/W08/P037/20261229T100133Z-official.cHowwm/prediction/demo01.png)
