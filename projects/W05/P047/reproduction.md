# P047 官方 ICP 复现

本机 Ubuntu 22.04.5、Python 3.10.12、Open3D 0.19.0、NumPy 1.26.4，运行线程数设为 2。使用发布的 10,829,466 字节点云包，校验上游发布的摘要并保存工作站 SHA-256。数据仅保存在本次本地课程工作区，点云包的单独再分发授权未核定。[官方示例](https://www.open3d.org/docs/0.19.0/tutorial/pipelines/icp_registration.html) · [数据包来源](https://github.com/isl-org/open3d_downloads/releases/tag/20220301-data)

启动器只拦截 Open3D 的绘图调用。该模式覆盖官方数据读取、初始评估、点到点与点到面配准以及输出矩阵，图形窗口未实测。

~~~bash
cd /media/ps/lanyuebot/ThirdWorks/allWorks
bash projects/W05/P047/verify.sh
~~~

| 官方阶段 | Fitness | 内点 RMSE（点云坐标单位） |
| --- | ---: | ---: |
| 初始 | 0.1747228 | 0.011771060 |
| 点到点 ICP | 0.3724495 | 0.007760179 |
| 点到面 ICP | 0.6209722 | 0.006581453 |

两个独立运行目录得到相同的打印指标。上游 CPU 版测试 6 项、课程测试 3 项均通过。[首次运行](../../../runs/W05/P047/20261229T095302Z-official.vv1vCa/stdout.log) · [独立复跑](../../../runs/W05/P047/20261229T095310Z-official.Ye7S0r/stdout.log) · [上游测试](../../../runs/W05/P047/20261229T095315Z-upstream-test.u9NlwK/stdout.log) · [课程测试](../../../runs/W05/P047/20261229T095317Z-contract.jS5lfh/stderr.log)
