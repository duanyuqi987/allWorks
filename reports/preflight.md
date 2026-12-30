# W00 工作站预检

2026-12-29 17:45:41（UTC+08:00）在目标主机本机执行。主机名为 ps，无线网地址为 192.168.35.28。两个工作区路径经设备号与 inode 核对指向同一目录。

| 项目 | 当场结果 | 执行依据 |
| --- | --- | --- |
| 宿主 | Ubuntu 22.04.5 LTS，x86_64，内核 6.8.0-149-generic | 依上游版本决定用户态环境 |
| 资源 | 32 个逻辑 CPU，62 GiB 内存，预检时约 42 GiB 可用，工作盘 ext4 约 2.1 TiB 可用 | 构建和模型缓存使用工作区 |
| GPU | PCI 10de:2c02 对应 GeForce RTX 5080。nvidia-smi 退出码 9，modinfo 没有当前内核的 nvidia 模块 | CUDA 可用性、显存和 GPU 案例仍需实测。[NVIDIA PCI 对照表](https://download.nvidia.com/XFree86/Linux-x86_64/595.45.04/README/supportedchips.html) |
| Python | 系统 3.10.12，交互 PATH 默认命中 Conda 3.13.9；宿主会话还携带 ROS 的 PYTHONPATH | 项目虚拟环境用显式解释器，运行记录器清除继承的 Python 路径。Humble 单独加载 |
| 工具链 | Git 2.34.1、G++ 12.3.0、CMake 4.5.1、ROS 2 Humble、colcon，存在 CUDA 13.0 的 nvcc | CUDA Toolkit 与驱动能力分别核验 |
| Docker | default 指向 unix:///var/run/docker.sock，daemon 29.10.1 | 本次记录验证到本机服务端 |
| 课程输入 | ZIP SHA-256 为 ddc58967c7e7c42e9146ce70ad07967a578a6175d3cdf29c1da93f919b332461；ZIP、索引与周 README 生成 95 项顺序 | 顺序从 W05/P033 起，到 W46/P095 止 |
| Git | allWorks 为普通父目录，课程上游各有独立 checkout | 课程产物保存在本地工作区 |

原始 [主机输出](../runs/W00/20261229T094541Z-host.9ju97n/stdout.log) · [错误输出](../runs/W00/20261229T094541Z-host.9ju97n/stderr.log) · [执行队列](../state/queue.tsv)
