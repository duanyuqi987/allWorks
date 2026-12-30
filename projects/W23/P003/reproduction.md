# P003 Betaflight 主机 SITL

使用源码的 `TARGET=SITL` 目标编译主机二进制，在只有回环的网络命名空间中运行官方测试程序。用例自带虚拟 GPS、合成动力学及虚拟遥控数据。

| 验收 | 结果 | 证据 |
| --- | --- | --- |
| 原版 SITL 构建 | GCC 原生构建退出 0。 | [构建命令](../../../runs/W23/P003/20261230T013614Z-env.hD82ZS/argv.sh) · [二进制摘要](../../../runs/W23/P003/20261230T013614Z-env.hD82ZS/binary.sha256) |
| `baseline` | 虚拟 GPS、模拟 RC 恢复、校准和模式标志通过。 | [官方场景命令](../../../runs/W23/P003/20261230T013708Z-official.tKwzHz/argv.sh) · [结果](../../../runs/W23/P003/20261230T013708Z-official.tKwzHz/stdout.log) |
| `rx_disable` | 停止模拟遥控数据后检测到保护生效和任务退出。 | [边界命令](../../../runs/W23/P003/20261230T013859Z-contract.XisDV3/argv.sh) · [结果](../../../runs/W23/P003/20261230T013859Z-contract.XisDV3/stdout.log) |
| 上游 `make test` | Clang 14 用户态工具链，130 组 GoogleTest 执行共 2608 项。构建和测试退出 0。 | [测试命令](../../../runs/W23/P003/20261230T014330Z-upstream-test.RmiznR/argv.sh) · [测试输出](../../../runs/W23/P003/20261230T014330Z-upstream-test.RmiznR/stdout.log) |

~~~bash
cd /media/ps/lanyuebot/ThirdWorks/allWorks
bash tools/run-check.sh W23 P003 env 480 -- bash "$PWD/projects/W23/P003/build.sh"
bash tools/run-check.sh W23 P003 official 145 -- unshare --user --map-root-user --net --kill-child bash -euc '
  ip link set lo up
  repo="$EW_ROOT/cache/P003/$(git -C "$EW_REPO" rev-parse HEAD)"
  cd "$EW_RUN_DIR"
  /usr/bin/python3 "$repo/src/test/sitl/sitl_harness.py" --binary "$repo/obj/main/betaflight_SITL.elf" --scenario baseline
'
~~~

[上游 SITL 入口](https://github.com/betaflight/betaflight/blob/bd0a31fe2c9b3d4e1ee1aed291ba9da4394c2c13/src/test/sitl/sitl_harness.py) · [源码许可](https://github.com/betaflight/betaflight/blob/bd0a31fe2c9b3d4e1ee1aed291ba9da4394c2c13/LICENSE)
