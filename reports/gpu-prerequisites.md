# GPU 专用案例的恢复入口

Ubuntu 工作站实测存在 NVIDIA PCI 设备。当前内核的驱动探针退出码为 9，CUDA 运行态尚未建立。项目要求分别从锁定上游版本核对。[主机证据](preflight.md) · [12 月 30 日驱动实测](nvidia-driver-20261230.md)

| 项目 | 当前查证 | 恢复后可执行的验收 |
| --- | --- | --- |
| P034 SAM 3 | 仓库明确要求 CUDA 12.6+ 与可用 GPU；权重访问另有审批 | 完成同环境张量探针和模型访问核验，运行文字提示到掩膜的官方图像例。[项目记录](../projects/W06/P034/reproduction.md) |
| P039 FoundationStereo | run_demo.py 把模型及双目图像明确移到 CUDA，深度按焦距乘基线除视差计算 | 用同一双目输入跑官方视差和米制点云，核对有效像素、深度单位与点云尺度。[固定提交入口](https://github.com/NVlabs/FoundationStereo/blob/6e8806816b533e4d13ddbb95ffa907b797060a62/scripts/run_demo.py#L66) |
| P042 FoundationPose | 估计器在构建阶段将网格及位姿候选放入 CUDA，并依赖渲染与神经细化路径 | 执行官方 RGB-D 首帧配准和后续跟踪，记录 4×4 物体到相机变换与失配诊断。[固定提交入口](https://github.com/NVlabs/FoundationPose/blob/a1b694b83e633c2cb6115b9063d940a687759392/estimater.py#L59) |
| P048 nvblox | CMake 要求 CUDA Toolkit，主深度融合和官方集成测试依赖 GPU | 在 CUDA 可用的状态下实跑 mapper 的 TSDF 范例并保存体素分配、距离和吞吐指标。[CUDA 构建入口](https://github.com/nvidia-isaac/nvblox/blob/5bd2d73da901ce0ba279c997a4c1f9f632b9309c/nvblox/CMakeLists.txt#L7) |
| P017 Isaac Lab | 官方执行路径需要匹配的 GPU 后端与驱动，当前 GPU 探针失败 | 确认选定版本的 GPU/仿真后端要求，先跑一个无界面的单任务，然后验证多环境终止与重置。[固定提交说明](https://github.com/isaac-sim/IsaacLab/blob/9ac1da9d12192428ccf6f27a22f057e5aa812655/README.md#L20) |
