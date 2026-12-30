# P015 EGO-Planner-Swarm 单机闭环复现

Ubuntu 22.04.5 x86_64，本机 ROS Humble 与 CycloneDDS，系统 Python 3.10。选用维护者 README 指定的 ROS 2 分支，源码使用 GPL-3.0。构建、安装和样条测试各自使用项目级目录。两次仿真均在单独的网络与进程命名空间中启动，目标位置由课程探针注入，地图由上游程序合成。

~~~bash
cd /media/ps/lanyuebot/ThirdWorks/allWorks
bash tools/run-check.sh W28 P015 env 600 -- bash "$PWD/projects/W28/P015/build.sh"
for mock in False True; do
  bash tools/run-check.sh W28 P015 official 120 -- unshare --user --map-root-user --net --pid --fork --mount-proc --kill-child     bash "$PWD/projects/W28/P015/run-sim.sh" "use_mockamap:=$mock" use_dynamic:=False
done
~~~

| 阶段 | 实跑结果 | 证据 |
| --- | --- | --- |
| 部署 | ROS 2 上游工作区构建通过 | [日志](../../../runs/W28/P015/20261230T015509Z-env.lPFdXD/stdout.log) |
| 官方案例 | 随机图 302996 点，单条 B 样条 24 控制点，记录到 10 个位置命令与 135 帧里程计，均为有限值且位置发生变化 | [测量](../../../runs/W28/P015/20261230T020240Z-official.cDYoe2/stdout.log) [仿真进程](../../../runs/W28/P015/20261230T020240Z-official.cDYoe2/launch.log) |
| 课程断言 | 替换 mock map 后仍有 299999 点、24 控制点、10 命令和 135 帧里程计 | [测量](../../../runs/W28/P015/20261230T020242Z-contract.pbsLTp/stdout.log) |
| 上游测试 | 3 包静态检查返回 1。313 项失败，15 项被跳过，10 项通过 | [命令](../../../runs/W28/P015/20261230T020100Z-upstream-test.MWipi3/argv.sh) [结果](../../../runs/W28/P015/20261230T020100Z-upstream-test.MWipi3/stdout.log) |

失败的 313 项来自 `flake8` 268、`lint_cmake` 30 和 `uncrustify` 15。`cppcheck` 的 15 项被标记跳过。`xmllint` 的 3 项和 `pep257` 的 7 项通过。当前确认单机真实话题闭环的首段数据，飞行到最终目标及多机避让仍未测量。


## 官方十机续跑

使用固定 ROS 2 分支的原始 `swarm.launch.py`。36 秒测量收齐 10 路里程计、10 个规划器来源和 442 条共享样条。10 架虚拟设备均移动超过 0.3 m，日志出现重复规划。在源时间跨度最大约 56 ms 的采样组里，观察到的最近机间距离为 0.792 m。测量窗口覆盖多机启动和重规划，完整航点结束与专门冲突诱发仍待验证。原上游静态检查失败状态尚在。[本次 JSON](../../../runs/W28/P015/20261230T060243Z-official.a1SKS8/metrics.json)

~~~bash
bash tools/run-check.sh W28 P015 official 110 -- unshare --user --map-root-user --net --pid --fork --mount-proc --kill-child   env EW_P015_SWARM_CHECK=1 bash "$PWD/projects/W28/P015/run-sim.sh" use_mockamap:=False use_dynamic:=False
~~~
