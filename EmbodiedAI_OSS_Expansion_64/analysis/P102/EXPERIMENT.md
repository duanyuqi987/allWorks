# P102 编码器里程计与合成噪声

L0 按米和弧度定义平面位姿。无噪声的等轮角直行和固定转弯半径的四分之一圆都可写出解析期望。负例覆盖零轮距、非有限轮角和负噪声标准差。噪声测试采用固定种子 102，检查结果可重复、且加噪估计和无噪声估计出现偏离。

| 等级 | 输入与结果 | 证据 |
| --- | --- | --- |
| L0 | 6 个离线断言通过。100 步直行时，无噪声估计 x 为 0.3584 m，y 为 0。使用固定噪声序列时 x 为 0.35917 m，y 为 0.00637 m，偏航为 0.00895 rad。 | [断言](../../runs/W50/P102/20261230T063204Z-offline.qhblsT/stderr.log) [结果](../../runs/W50/P102/20261230T063204Z-offline.fhno8R/stdout.log) |
| L1 官方位置传感器样例 | 通过离屏复现。在有效观测窗口内记录 396 帧，位置角范围 −0.258782～0.259088 rad，控制输出数值绝对峰值 12.48854。 | [测量](../../runs/W50/P102/20261230T063738Z-official.VS1NTB/stdout.log) [官方控制器日志](../../runs/W50/P102/20261230T063738Z-official.VS1NTB/official.log) [临时世界差异](../../runs/W50/P102/20261230T063738Z-official.VS1NTB/world-localization.patch) |
| L1 课程差速车 | 通过。采集 190 个同步样本，仿真时间 6.112 s，位移 0.5093 m，航向变化 1.4289 rad。干净里程计平面 RMSE 为 1.28 µm，合成噪声条件下为 5.463 mm。 | [指标](../../runs/W50/P102/20261230T063205Z-contract.qhF6gf/metrics.json) [全程数据](../../runs/W50/P102/20261230T063205Z-contract.qhF6gf/odometry.csv) |
| 上游 API 回归 | R2025a 的 `supervisor_get_position_orientation_pose` 报告 `OK`，原测试监督器完成一轮并退出。该测试覆盖嵌套节点位置、方向、相对位姿和追踪。设置 `scale` 时有空字段诊断，缩放变化未获运行证据。节点移除后出现原测试触发的无效引用诊断。 | [上游结果](../../runs/W50/P102/20261230T064059Z-upstream-test.96YfAz/upstream-results.txt) [运行日志](../../runs/W50/P102/20261230T064059Z-upstream-test.96YfAz/stdout.log) [测试源码对象锁](../../runs/W50/P102/20261230T064059Z-upstream-test.96YfAz/upstream-test-blobs.txt) |

运行的官方样例入口为 R2025a `position_sensor.wbt`。原样离线启动缺失 `RectangleArena` 等远端 PROTO。复跑把原版场地的五个 PROTO 映射到本地路径，临时世界使用基础背景与材质，并关闭电机声音。复跑采用发行包原始位置传感器控制器，保留关节和物理参数，并在八秒的墙钟窗口后结束。 [原始资源错误](../../envs/P102/official-preflight.yQI5iP/stdout.log) [本地 PROTO 对象锁](../../runs/W50/P102/20261230T063738Z-official.VS1NTB/upstream-asset-blobs.txt) [上游样例](https://github.com/cyberbotics/webots/blob/c6793d8f7230a311c4bc2a3101d9f1a8bc0aa01b/projects/samples/devices/worlds/position_sensor.wbt)

课程车在同一个 Webots 控制周期读取左右 `PositionSensor` 和 Supervisor 世界位姿，依次执行 100 步直行、70 步转弯、20 步停车。每个仿真轮角增量同时输入无噪声估计器和合成噪声估计器。干净估计与 Webots 参考共用理想差速运动学前提，精度数值适用于本测试模型。噪声输入固定为种子 102、每侧每步标准差 0.015 rad。

[复跑命令](../../labs/P102/README.md)
