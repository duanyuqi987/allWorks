# P038 官方案例复现

两次执行官方 Depth Pro，2268×3024 米制深度范围 0.609136 至 3.076764 m，测试 2 项。

样例使用上游 example.jpg 与 Apple 发布的 depth_pro.pt。为 CPU 选用 FP32，保留官方 CLI 的相机焦距推断和米制输出。两次长连接均因传输截断中止，按 Content-Range 分段补齐后校验总长度和 SHA-256。 上游树含示例和测试配置，未确认独立上游单测文件。

~~~bash
cd /media/ps/lanyuebot/ThirdWorks/allWorks
bash projects/W08/P038/verify.sh
~~~

[官方运行命令](../../../runs/W08/P038/20261229T101446Z-official.c5ogdI/argv.sh) · [案例输出](../../../runs/W08/P038/20261229T101446Z-official.c5ogdI/stdout.log) · [课程测试命令](../../../runs/W08/P038/20261229T101545Z-contract.LHkZhe/argv.sh) · [部署证据](../../../runs/W08/P038/20261229T100339Z-env.FWtVzS/stdout.log)
