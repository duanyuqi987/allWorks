# W12 P048 逐仓验收

提交 `5bd2d73da901ce0ba279c997a4c1f9f632b9309c`。 [上游仓库](https://github.com/nvidia-isaac/nvblox)

案例环境为 CUDA。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W12/P048/checkout.json) |
| 环境 | 通过 | [exit-code.txt](../../../runs/W12/P048/20261230T064538Z-env.o4w2bD/exit-code.txt) · [argv.sh](../../../runs/W12/P048/20261230T064538Z-env.o4w2bD/argv.sh) · [binaries.sha256](../../../runs/W12/P048/20261230T064538Z-env.o4w2bD/binaries.sha256) |
| 源码分析 | 通过 | [source.md](../../../projects/W12/P048/source.md) |
| 官方案例 | 通过 | [exit-code.txt](../../../runs/W12/P048/20261230T064422Z-official.3AcLHx/exit-code.txt) · [argv.sh](../../../runs/W12/P048/20261230T064422Z-official.3AcLHx/argv.sh) · [stdout.log](../../../runs/W12/P048/20261230T064422Z-official.3AcLHx/stdout.log) |
| 上游测试 | 通过 | [exit-code.txt](../../../runs/W12/P048/20261230T064538Z-upstream-test.UrFRSj/exit-code.txt) · [argv.sh](../../../runs/W12/P048/20261230T064538Z-upstream-test.UrFRSj/argv.sh) · [stdout.log](../../../runs/W12/P048/20261230T064538Z-upstream-test.UrFRSj/stdout.log) |
| 课程自动化 | 通过 | [exit-code.txt](../../../runs/W12/P048/20261230T064538Z-contract.UJeoZ9/exit-code.txt) · [argv.sh](../../../runs/W12/P048/20261230T064538Z-contract.UJeoZ9/argv.sh) · [metrics.json](../../../runs/W12/P048/20261230T064538Z-contract.UJeoZ9/metrics.json) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md) · [环境和输入锁](lock.json)

- P048 固定源码在 RTX 5080 完成合成平面和球场景，10 项通过，球内相机比较 15516 体素，LiDAR 比较 60892 体素，大误差均为 0。Mapper 11 项、无效深度 5 项通过。
