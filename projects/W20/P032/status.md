# W20 P032 逐仓验收

提交 `be1afa825809fab7b0f1ebd42db6c25a6e080cdb`。 [上游仓库](https://github.com/unitreerobotics/unitree_sdk2)

案例环境为 本地服务。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W20/P032/checkout.json) |
| 环境 | 通过 | [exit-code.txt](../../../runs/W20/P032/20261229T100859Z-build.yrct5o/exit-code.txt) |
| 源码分析 | 通过 | [source.md](../../../projects/W20/P032/source.md) |
| 官方案例 | 通过 | [exit-code.txt](../../../runs/W20/P032/20261229T101145Z-official.TiQjF0/exit-code.txt) · [argv.sh](../../../runs/W20/P032/20261229T101145Z-official.TiQjF0/argv.sh) · [stdout.log](../../../runs/W20/P032/20261229T101145Z-official.TiQjF0/stdout.log) |
| 上游测试 | 通过 | [exit-code.txt](../../../runs/W20/P032/20261229T101324Z-upstream-test.1JV23r/exit-code.txt) · [argv.sh](../../../runs/W20/P032/20261229T101324Z-upstream-test.1JV23r/argv.sh) |
| 课程自动化 | 通过 | [exit-code.txt](../../../runs/W20/P032/20261229T101154Z-contract.hnYEp5/exit-code.txt) · [argv.sh](../../../runs/W20/P032/20261229T101154Z-contract.hnYEp5/argv.sh) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md) · [环境和输入锁](lock.json)

- P032 Unitree HelloWorld 在两次回环复跑中各收 5 条消息，无发布者时为零；上游 JSON 编解码样例通过。
