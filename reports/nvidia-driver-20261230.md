# 2026-12-30 RTX 5080 驱动排查

工作站识别到 RTX 5080 PCI 设备 `10de:2c02`。运行内核是 `6.8.0-149-generic`，该内核的头文件已安装，Secure Boot 已关闭。设备当前没有绑定驱动，`nvidia-smi` 退出 9，`modinfo nvidia` 退出 1。 [实机探针](../runs/W00/20261230T013616Z-nvidia-diagnose.Ubv6w1/stdout.log)

现有 `nvidia-smi` 与 `/usr/src/nvidia-580.119.02` 都不归 APT 包管理。安装日志显示曾用 NVIDIA 安装器安装 580.119.02。当前 DKMS 列表只有 RealSense，未见 NVIDIA 项。 [主机错误和权限输出](../runs/W00/20261230T013616Z-nvidia-diagnose.Ubv6w1/stderr.log)

| 主机模拟 | 实测结果 |
| --- | --- |
| 当前内核的 620 预编译模块 | 依赖要求 `nvidia-kernel-common-620 <= 620.73.04-1`，APT 当前选中 620.85.02。模拟退出 100。 [依赖日志](../runs/W00/20261230T013616Z-nvidia-diagnose.Ubv6w1/stdout.log) |
| 620 开源模块与 DKMS | 指定工作站推荐的 open 分支和当前内核头文件，APT 依赖模拟退出 0。安装后还需验证 DKMS 是否实际构建成功。 [APT 模拟](../runs/W00/20261230T013741Z-nvidia-dkms-simulate.porKMH/stdout.log) |

当前 Codex 进程的 `NoNewPrivs=1`，`sudo -n -l` 明确拒绝提权。后续实际变更需管理员在工作站维护窗口处理原有 NVIDIA 安装器的残留，避免与 APT 安装方式混装。保留目前内核和可达远程终端。驱动安装后先核对 `dkms status`、`modinfo nvidia`、`lspci -nnk -d 10de:` 和 `nvidia-smi`，再逐项目验证框架张量或官方仿真探针。 [NVIDIA 内核模块官方说明](https://docs.nvidia.com/datacenter/tesla/driver-installation-guide/latest/kernel-modules.html) · [CUDA 驱动安装前检查](https://docs.nvidia.com/datacenter/tesla/driver-installation-guide/latest/pre-installation-actions.html) · [五个项目的恢复入口](gpu-prerequisites.md)

## 14:32 后的活动内核复查

活动内核为 `6.8.0-163-generic`。NVIDIA 模块和 `nvidia-smi` 均显示驱动 `595.112.13`，可见 RTX 5080、16,303 MiB 显存和计算能力 12.0。PyTorch `2.7.0+cu128` 的 CUDA 矩阵乘法数值误差为 0。CUDA Toolkit `13.0.88` 已构建并实跑 nvblox 的 `sm_120` 目标。 [CUDA 张量证据](../runs/W09/P039/20261230T063246Z-env.Qh3qVe/stdout.log) · [nvblox 工作站探针](../runs/W12/P048/20261230T064538Z-env.o4w2bD/stdout.log)
