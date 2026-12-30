# P048 nvblox 环境和复现

## 2026-12-30 工作站复查

识别到 RTX 5080（PCI 10de:2c02）。活动内核 6.8.0-149-generic 未绑定 NVIDIA 模块，nvidia-smi 退出 9。NoNewPrivs=1 阻止本会话提权，驱动尚未安装。
Ubuntu 推荐的 620 Open DKMS 依赖模拟通过，当前活动内核配套的预编译模块存在依赖冲突。模型、数据和上游源码入口见同目录的源码导读。[完整排查及原始证据](../../../reports/nvidia-driver-20261230.md) · [GPU 验收清单](../../../reports/gpu-prerequisites.md)

## 驱动恢复后复跑

在 Ubuntu 22.04、RTX 5080、驱动 `595.112.13` 和 CUDA Toolkit `13.0.88` 上，用固定源码构建 `sm_120`。关闭本次用不到的 PyTorch 包装和可视化 renderer。CMake 4.5 解析旧 gflags 时使用 `CMAKE_POLICY_VERSION_MINIMUM=3.5`。SQLite 下载发生 TLS 断流，改用固定链接和原 CMake 声明的摘要校验后本地提供源码。 [构建日志](../../../runs/W12/P048/20261230T063913Z-build.bfMCiy/stdout.log)

上游平面和球场景共 10 项通过，实测耗时 12.0 秒。球场景相机路径比较 15,516 个体素，LiDAR 路径比较 60,892 个体素。各自的 CPU 与 GPU 比较中超过上游允许误差的体素数均为 0。另有 Mapper 11 项、无效深度 5 项通过。素材由上游合成几何生成。

~~~bash
bash projects/W12/P048/verify.sh build
for phase in env official upstream-test contract; do
    bash projects/W12/P048/verify.sh "$phase" || break
done
~~~

## 本次验收证据

| 阶段 | 命令 | 输出 | 退出码 |
| --- | --- | --- | --- |
| 环境 | [命令](../../../runs/W12/P048/20261230T064538Z-env.o4w2bD/argv.sh) | [输出](../../../runs/W12/P048/20261230T064538Z-env.o4w2bD/binaries.sha256) | [退出码](../../../runs/W12/P048/20261230T064538Z-env.o4w2bD/exit-code.txt) |
| 官方案例 | [命令](../../../runs/W12/P048/20261230T064422Z-official.3AcLHx/argv.sh) | [输出](../../../runs/W12/P048/20261230T064422Z-official.3AcLHx/stdout.log) | [退出码](../../../runs/W12/P048/20261230T064422Z-official.3AcLHx/exit-code.txt) |
| 上游测试 | [命令](../../../runs/W12/P048/20261230T064538Z-upstream-test.UrFRSj/argv.sh) | [输出](../../../runs/W12/P048/20261230T064538Z-upstream-test.UrFRSj/stdout.log) | [退出码](../../../runs/W12/P048/20261230T064538Z-upstream-test.UrFRSj/exit-code.txt) |
| 课程断言 | [命令](../../../runs/W12/P048/20261230T064538Z-contract.UJeoZ9/argv.sh) | [输出](../../../runs/W12/P048/20261230T064538Z-contract.UJeoZ9/metrics.json) | [退出码](../../../runs/W12/P048/20261230T064538Z-contract.UJeoZ9/exit-code.txt) |
