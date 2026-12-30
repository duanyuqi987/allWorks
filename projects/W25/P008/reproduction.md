# P008 EdgeTX SDL 仿真复现

Ubuntu 22.04.5 x86_64，CMake 和 SDL2 构建 `simu` 与 `gtests-radio`。构建包含源码仓固定的 `stb` 子模块。当前配置关闭独立 Qt6 Companion 组件。运行时复用 P010 的本地 Xvfb 包，以软件渲染打开可见窗口，数据写入当前运行目录。源码使用 GPL-2.0，输入使用模拟器默认的空白本地配置。

~~~bash
cd /media/ps/lanyuebot/ThirdWorks/allWorks
bash tools/run-check.sh W25 P008 env 480 -- bash "$PWD/projects/W25/P008/setup.sh" -DDISABLE_COMPANION=ON
bash tools/run-check.sh W25 P008 official 50 -- unshare --user --map-root-user --mount --net --kill-child bash "$PWD/projects/W25/P008/run-simu.sh"
bash tools/run-check.sh W25 P008 upstream-test 120 -- unshare --user --map-root-user --net --kill-child bash -ec '
  rev=$(git -C "$EW_REPO" rev-parse HEAD)
  cd "$EW_ROOT/envs/P008/$rev/build"
  ./gtests-radio
'
~~~

| 阶段 | 实跑结果 | 证据 |
| --- | --- | --- |
| 部署 | SDL 可执行程序和无线电主机测试构建成功 | [构建](../../../runs/W25/P008/20261230T015552Z-env.PJmLLc/stdout.log) |
| 官方仿真 | 检测到 `EdgeTx Simu` 窗口，并保存虚拟屏幕原始帧 | [窗口](../../../runs/W25/P008/20261230T015844Z-official.5fm49j/windows.txt) [原始帧](../../../runs/W25/P008/20261230T015844Z-official.5fm49j/simulator-window.xwd) |
| 上游测试 | 38 套件共 256 项通过 | [日志](../../../runs/W25/P008/20261230T015844Z-upstream-test.W3iBAG/stdout.log) |
| 课程断言 | `--width invalid` 打印解释并返回 1 | [命令](../../../runs/W25/P008/20261230T015944Z-contract.iD5E6j/argv.sh) [日志](../../../runs/W25/P008/20261230T015944Z-contract.iD5E6j/invalid.log) |
