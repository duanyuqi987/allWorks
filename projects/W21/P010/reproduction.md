# P010 QGroundControl 地面站仿真复现

Ubuntu 22.04.5 x86_64，QGroundControl 官方 v5.0.8 AppImage，SHA-256 为 `06969c67ef58ea063def0a8271447a1cc385438c4a7df36813315b4475146737`。Ubuntu 包 Xvfb 和 xdotool 解包至项目环境，使用软件绘制。上游仓库提供 GPL-3.0 和 Apache-2.0 许可文件。仿真数据来自 P002 ArduCopter SITL，所有 UDP 收发在独立网络命名空间的回环地址上。 [官方发行](https://github.com/mavlink/qgroundcontrol/releases/tag/v5.0.8)

~~~bash
cd /media/ps/lanyuebot/ThirdWorks/allWorks
bash tools/run-check.sh W21 P010 env 420 -- bash "$PWD/projects/W21/P010/setup.sh"
for mode in --simple-boot-test --disconnect; do
  bash tools/run-check.sh W21 P010 contract 130 -- unshare --user --map-root-user --mount --net --kill-child     bash "$PWD/projects/W21/P010/run-qgc.sh" "$mode"
done
bash tools/run-check.sh W21 P010 official 130 -- unshare --user --map-root-user --mount --net --kill-child   bash "$PWD/projects/W21/P010/run-qgc.sh"
~~~

| 阶段 | 实跑结果 | 证据 |
| --- | --- | --- |
| 部署 | AppImage 与 Ubuntu 显示依赖解包、SHA-256 校验通过 | [摘要](../../../runs/W21/P010/20261230T014138Z-env.vDlWKA/inputs.sha256) |
| 官方案例 | QGC 绑定 UDP 14550，于启动后 22.370 秒确认 ArduCopter 心跳，识别为 1/1 四旋翼 | [应用日志](../../../runs/W21/P010/20261230T021016Z-official.dCyHzW/qgc.log) [SITL 日志](../../../runs/W21/P010/20261230T021016Z-official.dCyHzW/sitl.log) |
| 上游启动自检 | `--simple-boot-test` 退出 0 | [命令](../../../runs/W21/P010/20261230T020100Z-upstream-test.OxOdVC/argv.sh) [日志](../../../runs/W21/P010/20261230T020100Z-upstream-test.OxOdVC/stdout.log) |
| 课程断言 | 主动关闭 SITL 后，QGC 出现红色 `Comms Lost` 和 `Disconnect`，截图与文字识别成功 | [断链截图](../../../runs/W21/P010/20261230T021303Z-contract.pNktDf/qgc-toolbar.png) [断言日志](../../../runs/W21/P010/20261230T021303Z-contract.pNktDf/stdout.log) |

复跑需要 P002 已构建的 SITL、系统 Pillow 与 Tesseract。QGC 的封闭回环环境会记录组播加入失败，单播心跳和断链状态均有实测。
