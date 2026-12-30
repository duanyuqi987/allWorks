# W22 P011 逐仓验收

提交 `f58565492ef8fe1e0080e1101d40f775919204d5`。 [上游仓库](https://github.com/mavlink/MAVSDK)

案例环境为 仿真。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W22/P011/checkout.json) |
| 环境 | 通过 | [exit-code.txt](../../../runs/W22/P011/20261230T014011Z-env.rgFDo7/exit-code.txt) · [argv.sh](../../../runs/W22/P011/20261230T014011Z-env.rgFDo7/argv.sh) · [stdout.log](../../../runs/W22/P011/20261230T014011Z-env.rgFDo7/stdout.log) · [stderr.log](../../../runs/W22/P011/20261230T014011Z-env.rgFDo7/stderr.log) |
| 源码分析 | 通过 | [source.md](../../../projects/W22/P011/source.md) |
| 官方案例 | 通过 | [exit-code.txt](../../../runs/W22/P011/20261230T014721Z-official.UBZWfa/exit-code.txt) · [argv.sh](../../../runs/W22/P011/20261230T014721Z-official.UBZWfa/argv.sh) · [stdout.log](../../../runs/W22/P011/20261230T014721Z-official.UBZWfa/stdout.log) · [stderr.log](../../../runs/W22/P011/20261230T014721Z-official.UBZWfa/stderr.log) |
| 上游测试 | 通过 | [exit-code.txt](../../../runs/W22/P011/20261230T014138Z-upstream-test.Np3Y3r/exit-code.txt) · [argv.sh](../../../runs/W22/P011/20261230T014138Z-upstream-test.Np3Y3r/argv.sh) · [stdout.log](../../../runs/W22/P011/20261230T014138Z-upstream-test.Np3Y3r/stdout.log) |
| 课程自动化 | 通过 | [exit-code.txt](../../../runs/W22/P011/20261230T014723Z-contract.AeKbH5/exit-code.txt) · [argv.sh](../../../runs/W22/P011/20261230T014723Z-contract.AeKbH5/argv.sh) · [stdout.log](../../../runs/W22/P011/20261230T014723Z-contract.AeKbH5/stdout.log) · [stderr.log](../../../runs/W22/P011/20261230T014723Z-contract.AeKbH5/stderr.log) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md) · [环境和输入锁](lock.json)

- P011 官方 MAVSDK 4.7.0 原生异步 API 在 0.927 s 找到 ArduCopter SITL，并获得姿态。无对端超时和 9 项上游测试通过。
