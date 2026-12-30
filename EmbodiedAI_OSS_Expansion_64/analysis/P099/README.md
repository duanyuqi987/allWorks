# P099 Genesis World 通用仿真

W49 · A04，同时供 C11、D16 复用。Genesis 把场景中的刚体和其他物理求解器，以及可选的传感器和渲染器组织在 `Scene` 接口下。课程从合成落体及接触入手，跟踪时间步、碰撞点及 CPU 后端。

源码固定在 `c5c7499ed91fb41123d6414afdc6cc32433cb3a4`，声明 1.7.0。以同一固定提交在私有 CPU 环境运行了上游双箱接触和课程落体。两个碰撞选项各推进 8 步，独立落体推进 160 步并读取真实接触点。

[验收状态](status.md) · [源码路径](SOURCE_MAP.md) · [环境](ENV.md) · [实验与证据](EXPERIMENT.md) · [许可](LICENSE_REVIEW.md) · [复跑命令](../../labs/P099/README.md)
