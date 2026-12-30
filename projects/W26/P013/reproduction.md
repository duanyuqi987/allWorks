# P013 AirSim 原生 AirLib 复现

Ubuntu 22.04.5 x86_64，GCC 12.3、系统 Eigen 3.4。构建原版 CMake `AirLibUnitTests` 目标，同时固定 rpclib 2.3.0 的 `a663a1598a4b419123b2e13c0ae6a39c91dcf5b8`。AirLib 仓库使用 MIT 许可。原生物理用例使用虚拟初始状态，无需下载 Unreal 场景或传感器数据。

~~~bash
cd /media/ps/lanyuebot/ThirdWorks/allWorks
bash tools/run-check.sh W26 P013 env 480 -- bash "$PWD/projects/W26/P013/build.sh"
for mode in simulator pause upstream; do
  bash tools/run-check.sh W26 P013 contract 90 -- unshare --user --map-root-user --net --kill-child     bash "$PWD/projects/W26/P013/probe.sh" "$mode"
done
~~~

| 阶段 | 实跑结果 | 证据 |
| --- | --- | --- |
| 部署 | 原生库与官方 `AirLibUnitTests` 工具构建成功 | [日志](../../../runs/W26/P013/20261230T015042Z-env.lkUpJ7/stdout.log) [二进制摘要](../../../runs/W26/P013/20261230T015042Z-env.lkUpJ7/binary.sha256) |
| 官方案例的原生初段 | 按 `SimpleFlightTest` 组成车辆，3 ms 步长推进仿真约 111 ms，得到有限三维位置 | [测量](../../../runs/W26/P013/20261230T021016Z-official.sCiuaJ/stdout.log) |
| 上游全量测试 | 独立运行原版二进制，`Sun azimuth is not correct`，原程序退出 134 | [日志](../../../runs/W26/P013/20261230T015627Z-official.9OSvSP/stdout.log) |
| 原版目标子集 | 单独调用上游 Quaternion 和 Settings 用例，2 项通过 | [日志](../../../runs/W26/P013/20261230T021105Z-upstream-test.Qv24ba/stdout.log) |
| 课程断言 | 在继续推进后暂停世界，测量 45 ms 的停窗中仿真时钟保持不动 | [测量](../../../runs/W26/P013/20261230T021023Z-contract.Nenxnx/stdout.log) |

当前结果覆盖原生场景初始化、物理推进和暂停。原版测试在日期用例中止，Unreal 编辑器场景和官方飞行全过程还没有验收。

## 天体夹具和时区补跑

对照上游原夹具与仅传入匹配日期格式的私有副本，分别在 UTC 和 `America/Los_Angeles` 执行。四次运行均使用 C locale。格式补丁应用在运行目录中的临时夹具。

~~~bash
cd /media/ps/lanyuebot/ThirdWorks/allWorks
bash tools/run-check.sh W26 P013 upstream-test 50 -- unshare --user --map-root-user --net --kill-child   bash "$PWD/projects/W26/P013/run-celestial.sh" explicit-format America/Los_Angeles
~~~

| 夹具和时区 | 实测结果 | 证据 |
| --- | --- | --- |
| 原夹具，UTC | 数字月份解析失败，原版断言返回 1 | [日志](../../../runs/W26/P013/20261230T024851Z-upstream-test.dGuaPR/stderr.log) |
| 原夹具，America/Los_Angeles | 数字月份解析失败，原版断言仍返回 1 | [日志](../../../runs/W26/P013/20261230T024851Z-upstream-test.dfLGNy/stderr.log) |
| 显式英文月份，UTC | 太阳高度 2.5706°，月亮高度 −23.1709°，断言返回 1 | [日志](../../../runs/W26/P013/20261230T024851Z-upstream-test.4mYPpy/stdout.log) |
| 显式英文月份，America/Los_Angeles | 太阳高度 19.6892°、月亮高度 45.0165°、月相 0.4732，原有三个断言通过 | [日志](../../../runs/W26/P013/20261230T024851Z-upstream-test.aZ23rU/stdout.log) [补丁](../../../runs/W26/P013/20261230T024851Z-upstream-test.aZ23rU/fixture.patch) |
| 原版完整入口，America/Los_Angeles | 原二进制仍因太阳断言退出 134 | [日志](../../../runs/W26/P013/20261230T025034Z-upstream-test.4kVdAz/stderr.log) |
| 日期格式修正后的完整入口，America/Los_Angeles | 进入后续 `SimpleFlightTest`，车辆设定读取出现 SIGSEGV | [运行日志](../../../runs/W26/P013/20261230T025034Z-upstream-test.CM666v/stderr.log) [堆栈](../../../runs/W26/P013/20261230T025116Z-upstream-test.WYWQYa/stdout.log) |
