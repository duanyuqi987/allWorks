# P009 OpenHD 地面后端回环复现

Ubuntu 22.04.5 x86_64 的 CMake 构建上游 `OPENHD_PORTABLE_GROUND=ON` 配置。主机 `spdlog` 和源码内的 `fmt` 引用不兼容，经上游现成回退选择源码锁定的 `spdlog`。源码使用 GPL-3.0，测试数据是在本机生成的字节与空数据报。实跑只启用独立命名空间的 127.0.0.1。

~~~bash
cd /media/ps/lanyuebot/ThirdWorks/allWorks
bash tools/run-check.sh W26 P009 env 480 -- bash "$PWD/projects/W26/P009/setup.sh" -DCMAKE_DISABLE_FIND_PACKAGE_spdlog=TRUE
bash tools/run-check.sh W26 P009 upstream-test 120 -- unshare --user --map-root-user --net --kill-child bash -euc '
  ip link set lo up
  rev=$(git -C "$EW_REPO" rev-parse HEAD)
  ctest --test-dir "$EW_ROOT/envs/P009/$rev/build" -R "^(ground_udp|ground_help|ground_rx_worker)$" --output-on-failure
'
~~~

| 阶段 | 实跑结果 | 证据 |
| --- | --- | --- |
| 部署 | `openhd_ground`、`test_ground_udp`、`test_ground_rx_worker` 构建成功 | [日志](../../../runs/W26/P009/20261230T015737Z-env.KuBylO/stdout.log) |
| 官方案例 | CLI 帮助；二进制与空数据报往返、监听重启、空闲停止、错误地址检查通过 | [命令](../../../runs/W26/P009/20261230T015944Z-official.BMjhh5/argv.sh) [日志](../../../runs/W26/P009/20261230T015944Z-official.BMjhh5/stdout.log) |
| 上游测试 | 地面 CLI、UDP 和接收线程 3 项通过，用时 0.22 秒 | [日志](../../../runs/W26/P009/20261230T015944Z-upstream-test.ITEFNA/stdout.log) |
| 课程断言 | 伪造参数被拒绝，进程返回非零 | [命令](../../../runs/W26/P009/20261230T020100Z-contract.XsNAf0/argv.sh) [日志](../../../runs/W26/P009/20261230T020100Z-contract.XsNAf0/stdout.log) |
