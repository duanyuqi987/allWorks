# P011 MAVSDK 原生异步发现复现

Ubuntu 系统 Python 3.10 的独立环境安装上游 v4.7.0 原生 wheel，PyPI 公开 SHA-256 记录于 wheel-requirements.txt。ArduCopter SITL 使用 P002 的锁定二进制和默认参数。

## 复跑

~~~bash
cd /media/ps/lanyuebot/ThirdWorks/allWorks
bash tools/run-check.sh W22 P011 env 180 -- bash "$PWD/projects/W22/P011/setup.sh"
bash tools/run-check.sh W22 P011 official 55 -- unshare --user --map-root-user --net --kill-child bash "$PWD/projects/W22/P011/run-sitl.sh"
~~~

实测 0.927 s 发现飞控，取得有限欧拉角（度）。空回环等待在 0.751 s 返回 None。三个上游测试文件共 9 项通过。

使用发布分支 v4.7.0 附带的原生驱动。课程覆盖连接和普通遥测，起飞与任务流程留待独立仿真。

| 阶段 | 命令 | 日志 |
| --- | --- | --- |
| 环境 | [复跑命令](../../../runs/W22/P011/20261230T014011Z-env.rgFDo7/argv.sh) | [原始日志](../../../runs/W22/P011/20261230T014011Z-env.rgFDo7/stdout.log) |
| 官方案例 | [复跑命令](../../../runs/W22/P011/20261230T014721Z-official.UBZWfa/argv.sh) | [原始日志](../../../runs/W22/P011/20261230T014721Z-official.UBZWfa/stdout.log) |
| 上游测试 | [复跑命令](../../../runs/W22/P011/20261230T014138Z-upstream-test.Np3Y3r/argv.sh) | [原始日志](../../../runs/W22/P011/20261230T014138Z-upstream-test.Np3Y3r/stdout.log) |
| 无对端 | [复跑命令](../../../runs/W22/P011/20261230T014723Z-contract.AeKbH5/argv.sh) | [原始日志](../../../runs/W22/P011/20261230T014723Z-contract.AeKbH5/stdout.log) |
