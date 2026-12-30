# P018 官方案例复现

官方 SO101PickCube 在 CPU 短程推进 8 步；动作 1×6，控制步长 20 ms、物理步长 5 ms；上游 21 项和课程 2 项通过。

依赖来自仓库 CPU 锁文件。frozen 同步后单独将 mujoco-warp 修正到 4.2.0，保持上游 uv.lock 原文件。资产缓存指向工作区。固定种子 7，CPU Warp 执行并校验两次短滚动状态。

~~~bash
cd /media/ps/lanyuebot/ThirdWorks/allWorks
bash projects/W13/P018/verify.sh
~~~

[官方运行命令](../../../runs/W13/P018/20261229T101537Z-official.g2aiZA/argv.sh) · [案例输出](../../../runs/W13/P018/20261229T101537Z-official.g2aiZA/stdout.log) · [课程测试命令](../../../runs/W13/P018/20261229T101605Z-contract.EFtcYw/argv.sh) · [部署证据](../../../runs/W13/P018/20261229T100859Z-env.fEQQEM/stdout.log) · [上游测试](../../../runs/W13/P018/20261229T101550Z-upstream-test.QXLYpv/stdout.log)
