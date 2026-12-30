# W28 P014 逐仓验收

提交 `41be219fe4ecc43bf0e0c2b42a523f8755ccc0bd`。 [上游仓库](https://github.com/HKUST-Aerial-Robotics/Fast-Planner)

案例环境为 仿真。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W28/P014/checkout.json) |
| 环境 | 通过 | [exit-code.txt](../../../runs/W28/P014/20261230T060003Z-env.rS4ddm/exit-code.txt) · [argv.sh](../../../runs/W28/P014/20261230T060003Z-env.rS4ddm/argv.sh) · [stdout.log](../../../runs/W28/P014/20261230T060003Z-env.rS4ddm/stdout.log) · [image.lock](../../../runs/W28/P014/20261230T060003Z-env.rS4ddm/image.lock) · [packages.sha256](../../../runs/W28/P014/20261230T060003Z-env.rS4ddm/packages.sha256) · [exit-code.txt](../../../runs/W28/P014/20261230T060450Z-build.is4Gnt/exit-code.txt) · [stdout.log](../../../runs/W28/P014/20261230T060450Z-build.is4Gnt/stdout.log) · [jammy-compat.patch](../../../runs/W28/P014/20261230T060450Z-build.is4Gnt/jammy-compat.patch) |
| 源码分析 | 通过 | [source.md](../../../projects/W28/P014/source.md) |
| 官方案例 | 通过 | [exit-code.txt](../../../runs/W28/P014/20261230T060628Z-official.O6sRnR/exit-code.txt) · [argv.sh](../../../runs/W28/P014/20261230T060628Z-official.O6sRnR/argv.sh) · [stdout.log](../../../runs/W28/P014/20261230T060628Z-official.O6sRnR/stdout.log) · [launch.log](../../../runs/W28/P014/20261230T060628Z-official.O6sRnR/launch.log) · [inputs.sha256](../../../runs/W28/P014/20261230T060628Z-official.O6sRnR/inputs.sha256) |
| 上游测试 | 通过 | [exit-code.txt](../../../runs/W28/P014/20261230T060517Z-upstream-test.vbkCt2/exit-code.txt) · [argv.sh](../../../runs/W28/P014/20261230T060517Z-upstream-test.vbkCt2/argv.sh) · [stdout.log](../../../runs/W28/P014/20261230T060517Z-upstream-test.vbkCt2/stdout.log) · [gtest-uav_utils-test.xml](../../../runs/W28/P014/20261230T060517Z-upstream-test.vbkCt2/gtest-uav_utils-test.xml) |
| 课程自动化 | 通过 | [exit-code.txt](../../../runs/W28/P014/20261230T060628Z-contract.ZDmecZ/exit-code.txt) · [argv.sh](../../../runs/W28/P014/20261230T060628Z-contract.ZDmecZ/argv.sh) · [stdout.log](../../../runs/W28/P014/20261230T060628Z-contract.ZDmecZ/stdout.log) · [exit-code.txt](../../../runs/W28/P014/20261230T060003Z-contract.NJLw1W/exit-code.txt) · [argv.sh](../../../runs/W28/P014/20261230T060003Z-contract.NJLw1W/argv.sh) · [stdout.log](../../../runs/W28/P014/20261230T060003Z-contract.NJLw1W/stdout.log) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md) · [环境和输入锁](lock.json)

- P014 Jammy ROS 1 离屏仿真闭环通过，平面终点误差 0.030 m，默认高度低约 0.39 m。上游 7 项 GTest 经构建兼容后通过。课程验证了轨迹连续性和占据区无路径返回。点云节点关闭时仍报 Boost 互斥锁异常。
