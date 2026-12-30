# W11 P045 逐仓验收

提交 `4452a3c4ab75b1cde34e5505a36ec3f9edcdc4c4`。 [上游仓库](https://github.com/UZ-SLAMLab/ORB_SLAM3)

案例环境为 CPU。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W11/P045/checkout.json) |
| 环境 | 通过 | [exit-code.txt](../../../runs/W11/P045/20261230T014144Z-build.V9GC5E/exit-code.txt) |
| 源码分析 | 通过 | [source.md](../../../projects/W11/P045/source.md) |
| 官方案例 | 通过 | [exit-code.txt](../../../runs/W11/P045/20261230T014841Z-official.5WWmPH/exit-code.txt) · [metrics.json](../../../runs/W11/P045/20261230T014841Z-official.5WWmPH/metrics.json) · [inputs.sha256](../../../runs/W11/P045/20261230T014841Z-official.5WWmPH/inputs.sha256) |
| 上游测试 | 通过 | [exit-code.txt](../../../runs/W11/P045/20261230T014149Z-upstream-test.1AWYA0/exit-code.txt) · [stdout.log](../../../runs/W11/P045/20261230T014149Z-upstream-test.1AWYA0/stdout.log) |
| 课程自动化 | 通过 | [exit-code.txt](../../../runs/W11/P045/20261230T014923Z-contract.b7xxeP/exit-code.txt) · [metrics.json](../../../runs/W11/P045/20261230T014923Z-contract.b7xxeP/metrics.json) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md) · [环境和输入锁](lock.json)

- P045 官方 TUM RGB-D fr1/xyz 输入 792 帧，轨迹输出 792 帧，ATE 0.01055 m、1 秒平移 RPE 0.01734 m。独立复跑和原版 CLI 边界通过。
