# P043 官方案例复现

官方苹果录像前 16 帧、36 个查询点，可见比例 0.8420。上游 2 项和课程 2 项断言通过。

用官方 README 的 CoTracker3 Offline 接口，输入官方 apple.mp4 前 16 帧。为 CPU 缩短视频并使用 6×6 网格，加载已锁定的 scaled_offline 权重。
两次真实推理保存 1×16×36×2 的像素轨迹及可见性，打印的可见比例均为 0.8420138955。首帧查询锚点误差不超过 1e-4 px。官方 CPU 采样器测试两项通过。

~~~bash
cd /media/ps/lanyuebot/ThirdWorks/allWorks
bash projects/W07/P043/verify.sh
~~~

[环境清单](../../../runs/W07/P043/20261229T095749Z-env.0etuDK/pip-freeze.txt) · [正式运行日志](../../../runs/W07/P043/20261229T100130Z-official.sDyN1u/stdout.log) · [输入摘要](../../../runs/W07/P043/20261229T100130Z-official.sDyN1u/inputs.sha256) · [课程测试](../../../runs/W07/P043/20261229T100136Z-contract.UoKHCp/stderr.log) · [上游测试](../../../runs/W07/P043/20261229T100135Z-upstream-test.7aGNmn/stderr.log) · [固定权重与许可](https://huggingface.co/facebook/cotracker3/tree/bf55ea50d4390e1820a267f131cd6587240fb2c5) · [指标](../../../runs/W07/P043/20261229T100130Z-official.sDyN1u/metrics.json)
