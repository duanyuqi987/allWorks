# P017 Isaac Lab 环境和复现

## 2026-12-30 工作站复查

识别到 RTX 5080（PCI 10de:2c02）。活动内核 6.8.0-149-generic 未绑定 NVIDIA 模块，nvidia-smi 退出 9。NoNewPrivs=1 阻止本会话提权，驱动尚未安装。
Ubuntu 推荐的 620 Open DKMS 依赖模拟通过，当前活动内核配套的预编译模块存在依赖冲突。模型、数据和上游源码入口见同目录的源码导读。[完整排查及原始证据](../../../reports/nvidia-driver-20261230.md) · [GPU 验收清单](../../../reports/gpu-prerequisites.md)

官方 CUDA Cartpole仍待运行。先验证 Isaac Sim 与 Isaac Lab 的受支持 GPU 组合，然后运行无窗口单任务，检查终止和重置。
