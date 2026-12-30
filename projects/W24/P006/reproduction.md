# P006 ESP-Drone 固件构建与主机 PID 验证

## 复跑入口

在 Ubuntu 22.04.5 x86_64 的项目目录，使用 ESP-IDF `v5.5.1` 和 RISC-V 交叉编译器。构建脚本从固定 ESP-Drone 提交导出源码至 `envs/P006/`，上游 CI 的 P4 命令为 `idf.py -B build-esp32p4 -D IDF_TARGET=esp32p4 build`。工作区复跑命令如下。 [上游工作流](https://github.com/espressif/esp-drone/blob/9d5a4f85199ea056f40472b2248e10dcb6988b5c/.github/workflows/build_project.yml#L47)

~~~bash
cd /media/ps/lanyuebot/ThirdWorks/allWorks
bash tools/run-check.sh W24 P006 official 720 -- \
  unshare --user --map-root-user --net --kill-child taskset -c 0-5 \
  bash "$PWD/projects/W24/P006/build-p4.sh" host
bash tools/run-check.sh W24 P006 contract 35 -- \
  unshare --user --map-root-user --net --kill-child \
  bash "$PWD/projects/W24/P006/run-pid-host.sh"
~~~

每次运行的 `argv.sh`、`stdout.log`、`stderr.log` 和 `exit-code.txt` 存在独立的 `runs/W24/P006/` 子目录，前台运行可用 Ctrl+C 停止。隔离工作区中的 `build-esp32p4/` 保存固件产物。编译前需要已安装的本项目 SDK、工具链及 Python 环境，版本和摘要见 [lock.json](lock.json)。

## 官方 ESP32-P4 构建实测

2026-12-30 14:01:05（UTC+08:00）构建退出 0。RISC-V GCC `14.2.0` 交叉编译并链接上游源码，生效配置为 `CONFIG_TRANSPORT_NONE=y` 和 `CONFIG_TARGET_PORTABLE_SAFE=y`。Git 导出的源码目录缺少 Git 元数据，镜像报告中的 `App version` 为 `1`，实际源码提交记录在本次 `commit.txt`。 [编译日志](../../../runs/W24/P006/20261230T055647Z-official.F5j7wH/stdout.log) · [退出码](../../../runs/W24/P006/20261230T055647Z-official.F5j7wH/exit-code.txt) · [源码提交](../../../runs/W24/P006/20261230T055647Z-official.F5j7wH/commit.txt)

| 产物 | 实测 | 证据 |
| --- | --- | --- |
| `ESPDrone.elf` | 32 位小端 RISC-V 可执行文件，6,429,168 字节 | [ELF 头](../../../runs/W24/P006/20261230T060158Z-build.3ZrtlI/elf-header.txt) |
| `ESPDrone.bin` | 266,480 字节，应用分区 1 MiB，剩余约 75% | [镜像头与完整性](../../../runs/W24/P006/20261230T060158Z-build.3ZrtlI/ESPDrone-image.txt) |
| `bootloader.bin` | 23,584 字节，引导空间剩余约 59% | [镜像头与完整性](../../../runs/W24/P006/20261230T060158Z-build.3ZrtlI/bootloader-image.txt) |
| `partition-table.bin` | 3,072 字节，表位于 `0x10000`，`factory` 位于 `0x20000` | [分区表](../../../runs/W24/P006/20261230T060158Z-build.3ZrtlI/partition-table.csv) |

ESP-IDF 工具对两个镜像确认芯片标识为 ESP32-P4，校验和、镜像附加哈希及分区验证通过。配置检查另用合成输入验证正常配置及三种启用无线的反例。编译日志保留 CMake 兼容性、C 源码和链接器警告，链接器在本次构建中自动补齐了 `--end-group`。 [产物复查命令](../../../runs/W24/P006/20261230T060158Z-build.3ZrtlI/argv.sh) · [复查日志](../../../runs/W24/P006/20261230T060158Z-build.3ZrtlI/stdout.log) · [产物摘要](../../../runs/W24/P006/20261230T055647Z-official.F5j7wH/firmware.json) · [配置断言](../../../runs/W24/P006/20261230T055841Z-build.gqUvAn/stdout.log) · [CMake 警告](../../../runs/W24/P006/20261230T055647Z-official.F5j7wH/stderr.log)

本次验收范围为上游 CI 的 ESP-IDF 5.5 系列、ESP32-P4 这一组合及产物检查。上游仓库在该提交的 CI 中有目标构建和文档拼写检查，实际 P4 构建目录的 CTest 枚举为零。板上自检、传感器、通信、飞行和其余芯片及 SDK 矩阵组合未执行。 [上游入口扫描](../../../runs/W24/P006/20261230T060158Z-upstream-test.SYVKyP/stdout.log) · [CTest 枚举](../../../runs/W24/P006/20261230T060158Z-upstream-test.SYVKyP/ctest-list.json)

## 环境准备与失败记录

| 阶段 | 实跑结果 | 证据 |
| --- | --- | --- |
| Docker 镜像 | 两次超时退出 124，第三次读取大层时遇到 EOF，退出 1 | [第一次](../../../runs/W24/P006/20261230T014138Z-env.rbm7JC/stdout.log) · [第二次](../../../runs/W24/P006/20261230T015042Z-env.lJSIy5/stdout.log) · [EOF](../../../runs/W24/P006/20261230T024731Z-env.hHbf5D/stderr.log) |
| 主机工具链 | 使用发行工具摘要核验 `riscv32-esp-elf`、Ninja 和 ROM ELF，安装退出 0 | [发行工具摘要](../../../runs/W24/P006/20261230T030018Z-fetch.BFsdjL/idf-toolchain.sha256) · [安装日志](../../../runs/W24/P006/20261230T030210Z-env.bbX0FY/stdout.log) |
| Python 环境 | Python 3.10.12 独立环境，依赖检查通过 | [依赖版本](../../../runs/W24/P006/20261230T030228Z-env.TosYRU/pip-freeze.txt) · [检查日志](../../../runs/W24/P006/20261230T030228Z-env.TosYRU/stderr.log) |
| 首次离线配置 | SDK 在选芯片前尝试下载缺失子模块，在网络隔离环境中退出 1 | [CMake 报错](../../../runs/W24/P006/20261230T030250Z-official.EfHwSD/stderr.log) |
| 补齐子模块 | 联网准备阶段按 SDK gitlink 取齐 25 个递归子模块，退出 0 | [命令](../../../runs/W24/P006/20261230T055425Z-fetch.s5R6d1/argv.sh) · [子模块版本](../../../runs/W24/P006/20261230T055425Z-fetch.s5R6d1/idf-submodules.txt) |

## 课程 PID 实测

GCC 编译并链接上游 GPL-3.0 的 `pid.c`、`filter.c` 和 `num.c`。人工阶跃输入输出 2.100，稳态总输出限幅 3.000，积分限幅 0.500，复位后输出为 0.000，最新复跑退出 0。`num.c` 的其他数值例程有指针别名编译警告，本例调用它的限幅函数。 [最新日志](../../../runs/W24/P006/20261230T060158Z-contract.yZNef4/stdout.log) · [输入摘要](../../../runs/W24/P006/20261230T060158Z-contract.yZNef4/inputs.sha256) · [首次日志](../../../runs/W24/P006/20261230T021016Z-contract.LYSoaK/stdout.log)
