# W09 P042 逐仓验收

提交 `a1b694b83e633c2cb6115b9063d940a687759392`。 [上游仓库](https://github.com/NVlabs/FoundationPose)

案例环境为 CUDA。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W09/P042/checkout.json) |
| 环境 | 通过 | [stdout.log](../../../runs/W09/P042/20261230T064844Z-env.rPHuV6/stdout.log) · [stdout.log](../../../runs/W09/P042/20261230T065214Z-env.OZVzM3/stdout.log) · [stdout.log](../../../runs/W09/P042/20261230T070106Z-env.coj6DC/stdout.log) · [stdout.log](../../../runs/W09/P042/20261230T065134Z-build.iK0Xct/stdout.log) · [stdout.log](../../../runs/W09/P042/20261230T065612Z-build.7mf6xX/stdout.log) · [stdout.log](../../../runs/W09/P042/20261230T070552Z-upstream-test.ECEHgH/stdout.log) · [exit-code.txt](../../../runs/W09/P042/20261230T064844Z-env.rPHuV6/exit-code.txt) · [exit-code.txt](../../../runs/W09/P042/20261230T065134Z-build.iK0Xct/exit-code.txt) · [exit-code.txt](../../../runs/W09/P042/20261230T065214Z-env.OZVzM3/exit-code.txt) · [exit-code.txt](../../../runs/W09/P042/20261230T065612Z-build.7mf6xX/exit-code.txt) · [exit-code.txt](../../../runs/W09/P042/20261230T070106Z-env.coj6DC/exit-code.txt) · [exit-code.txt](../../../runs/W09/P042/20261230T070552Z-upstream-test.ECEHgH/exit-code.txt) |
| 源码分析 | 通过 | [source.md](../../../projects/W09/P042/source.md) |
| 官方案例 | 通过 | [exit-code.txt](../../../runs/W09/P042/20261230T070529Z-official.uM3Ggk/exit-code.txt) · [metrics.json](../../../runs/W09/P042/20261230T070529Z-official.uM3Ggk/metrics.json) · [1581120424100262102.txt](../../../runs/W09/P042/20261230T070529Z-official.uM3Ggk/demo/ob_in_cam/1581120424100262102.txt) · [1581120424148532296.txt](../../../runs/W09/P042/20261230T070529Z-official.uM3Ggk/demo/ob_in_cam/1581120424148532296.txt) |
| 上游测试 | 无独立测试 | [source.md](../../../projects/W09/P042/source.md) |
| 课程自动化 | 通过 | [stdout.log](../../../runs/W09/P042/20261230T065612Z-contract.Vf2QtQ/stdout.log) · [exit-code.txt](../../../runs/W09/P042/20261230T065612Z-contract.Vf2QtQ/exit-code.txt) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md) · [环境和输入锁](lock.json)

- P042 RTX 5080 上原版 mustard0 用官方权重完成首帧注册和次帧跟踪，252 个注册候选完成打分。两份对象到相机位姿通过刚体矩阵断言，帧间变化 0.4902 mm、1.4748°。课程空掩膜和未初始化跟踪负例通过。
