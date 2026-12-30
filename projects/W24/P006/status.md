# W24 P006 逐仓验收

提交 `9d5a4f85199ea056f40472b2248e10dcb6988b5c`。 [上游仓库](https://github.com/espressif/esp-drone)

案例环境为 固件构建。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W24/P006/checkout.json) |
| 环境 | 通过 | [idf-toolchain.sha256](../../../runs/W24/P006/20261230T030018Z-fetch.BFsdjL/idf-toolchain.sha256) · [stdout.log](../../../runs/W24/P006/20261230T030210Z-env.bbX0FY/stdout.log) · [pip-freeze.txt](../../../runs/W24/P006/20261230T030228Z-env.TosYRU/pip-freeze.txt) · [idf-submodules.txt](../../../runs/W24/P006/20261230T055425Z-fetch.s5R6d1/idf-submodules.txt) · [exit-code.txt](../../../runs/W24/P006/20261230T030018Z-fetch.BFsdjL/exit-code.txt) · [exit-code.txt](../../../runs/W24/P006/20261230T030210Z-env.bbX0FY/exit-code.txt) · [exit-code.txt](../../../runs/W24/P006/20261230T030228Z-env.TosYRU/exit-code.txt) · [exit-code.txt](../../../runs/W24/P006/20261230T055425Z-fetch.s5R6d1/exit-code.txt) |
| 源码分析 | 通过 | [source.md](../../../projects/W24/P006/source.md) |
| 官方案例 | 通过 | [exit-code.txt](../../../runs/W24/P006/20261230T055647Z-official.F5j7wH/exit-code.txt) · [argv.sh](../../../runs/W24/P006/20261230T055647Z-official.F5j7wH/argv.sh) · [stdout.log](../../../runs/W24/P006/20261230T055647Z-official.F5j7wH/stdout.log) · [firmware.json](../../../runs/W24/P006/20261230T055647Z-official.F5j7wH/firmware.json) · [exit-code.txt](../../../runs/W24/P006/20261230T060158Z-build.3ZrtlI/exit-code.txt) · [stdout.log](../../../runs/W24/P006/20261230T060158Z-build.3ZrtlI/stdout.log) · [stdout.log](../../../runs/W24/P006/20261230T055841Z-build.gqUvAn/stdout.log) · [exit-code.txt](../../../runs/W24/P006/20261230T055841Z-build.gqUvAn/exit-code.txt) |
| 上游测试 | 无独立测试 | [exit-code.txt](../../../runs/W24/P006/20261230T060158Z-upstream-test.SYVKyP/exit-code.txt) · [ctest-list.json](../../../runs/W24/P006/20261230T060158Z-upstream-test.SYVKyP/ctest-list.json) · [stdout.log](../../../runs/W24/P006/20261230T060158Z-upstream-test.SYVKyP/stdout.log) |
| 课程自动化 | 通过 | [exit-code.txt](../../../runs/W24/P006/20261230T060158Z-contract.yZNef4/exit-code.txt) · [argv.sh](../../../runs/W24/P006/20261230T060158Z-contract.yZNef4/argv.sh) · [stdout.log](../../../runs/W24/P006/20261230T060158Z-contract.yZNef4/stdout.log) · [stderr.log](../../../runs/W24/P006/20261230T060158Z-contract.yZNef4/stderr.log) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md) · [环境和输入锁](lock.json)

- P006 ESP-IDF v5.5.1 离线构建上游 ESP32-P4 无无线诊断固件并校验 RISC-V ELF、镜像和分区。应用 266,480 字节，应用分区约余 75%。上游 PID 主机断言通过。板上运行及其余上游矩阵未验收。
