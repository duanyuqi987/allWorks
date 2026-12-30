# W26 P013 逐仓验收

提交 `1ca93f6f77e4e8a39b2b241c1fe2764da4d7dd41`。 [上游仓库](https://github.com/microsoft/AirSim)

案例环境为 仿真。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W26/P013/checkout.json) |
| 环境 | 通过 | [exit-code.txt](../../../runs/W26/P013/20261230T015042Z-env.lkUpJ7/exit-code.txt) · [argv.sh](../../../runs/W26/P013/20261230T015042Z-env.lkUpJ7/argv.sh) · [stdout.log](../../../runs/W26/P013/20261230T015042Z-env.lkUpJ7/stdout.log) · [stderr.log](../../../runs/W26/P013/20261230T015042Z-env.lkUpJ7/stderr.log) |
| 源码分析 | 通过 | [source.md](../../../projects/W26/P013/source.md) |
| 官方案例 | 通过 | [exit-code.txt](../../../runs/W26/P013/20261230T021016Z-official.sCiuaJ/exit-code.txt) · [argv.sh](../../../runs/W26/P013/20261230T021016Z-official.sCiuaJ/argv.sh) · [stdout.log](../../../runs/W26/P013/20261230T021016Z-official.sCiuaJ/stdout.log) |
| 上游测试 | 失败 | [exit-code.txt](../../../runs/W26/P013/20261230T025034Z-upstream-test.4kVdAz/exit-code.txt) · [argv.sh](../../../runs/W26/P013/20261230T025034Z-upstream-test.4kVdAz/argv.sh) · [stderr.log](../../../runs/W26/P013/20261230T025034Z-upstream-test.4kVdAz/stderr.log) · [exit-code.txt](../../../runs/W26/P013/20261230T025034Z-upstream-test.CM666v/exit-code.txt) · [argv.sh](../../../runs/W26/P013/20261230T025034Z-upstream-test.CM666v/argv.sh) · [stdout.log](../../../runs/W26/P013/20261230T025034Z-upstream-test.CM666v/stdout.log) · [stderr.log](../../../runs/W26/P013/20261230T025034Z-upstream-test.CM666v/stderr.log) |
| 课程自动化 | 通过 | [exit-code.txt](../../../runs/W26/P013/20261230T021023Z-contract.Nenxnx/exit-code.txt) · [argv.sh](../../../runs/W26/P013/20261230T021023Z-contract.Nenxnx/argv.sh) · [stdout.log](../../../runs/W26/P013/20261230T021023Z-contract.Nenxnx/stdout.log) · [exit-code.txt](../../../runs/W26/P013/20261230T024851Z-upstream-test.aZ23rU/exit-code.txt) · [argv.sh](../../../runs/W26/P013/20261230T024851Z-upstream-test.aZ23rU/argv.sh) · [stdout.log](../../../runs/W26/P013/20261230T024851Z-upstream-test.aZ23rU/stdout.log) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md) · [环境和输入锁](lock.json)

- P013 AirLib 通过原生步进、暂停与 2 个原版独立用例。日期格式与 LA 时区补跑验证 3 个天体断言，原套件仍失败。
- P013 原版天体夹具的英文月份与默认格式不符。校正日期并固定 LA 时区后天体夹具通过，完整入口随后在 SimpleFlight 车辆配置中出现 SIGSEGV。
