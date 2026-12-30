# P099 源码路径

分析提交为 `c5c7499ed91fb41123d6414afdc6cc32433cb3a4`。

| 路径 | 观察点 |
| --- | --- |
| [`genesis.init`](https://github.com/Genesis-Embodied-AI/genesis-world/blob/c5c7499ed91fb41123d6414afdc6cc32433cb3a4/genesis/__init__.py#L93) | 选择物理后端及精度，初始化 Quadrants 编译和运行所需的进程状态。 |
| [实体添加](https://github.com/Genesis-Embodied-AI/genesis-world/blob/c5c7499ed91fb41123d6414afdc6cc32433cb3a4/genesis/engine/scene.py#L388) 与 [场景构建](https://github.com/Genesis-Embodied-AI/genesis-world/blob/c5c7499ed91fb41123d6414afdc6cc32433cb3a4/genesis/engine/scene.py#L1044) | 将材料、几何和实体实例加入场景，再分配并行环境及求解器资源。 |
| [`Scene.step`](https://github.com/Genesis-Embodied-AI/genesis-world/blob/c5c7499ed91fb41123d6414afdc6cc32433cb3a4/genesis/engine/scene.py#L1264) | 推进仿真器并按参数更新可视化，记录场景步数。 |
| [刚体子步](https://github.com/Genesis-Embodied-AI/genesis-world/blob/c5c7499ed91fb41123d6414afdc6cc32433cb3a4/genesis/engine/solvers/rigid/rigid_solver.py#L1604) | 在刚体求解路径中运行碰撞、约束及积分子步骤。 |
| [CPU 入门示例](https://github.com/Genesis-Embodied-AI/genesis-world/blob/c5c7499ed91fb41123d6414afdc6cc32433cb3a4/examples/tutorials/hello_genesis.py) | CPU 初始化、添加平面与 Franka MJCF、构建后推进 1000 步。 |
| [双箱接触流形](https://github.com/Genesis-Embodied-AI/genesis-world/blob/c5c7499ed91fb41123d6414afdc6cc32433cb3a4/examples/collision/contact_manifold.py) | 比较扰动重检与接触面裁剪的接触点数量。支持设定步数和禁用窗口。 |
| [CPU 后端冒烟测试](https://github.com/Genesis-Embodied-AI/genesis-world/blob/c5c7499ed91fb41123d6414afdc6cc32433cb3a4/tests/core/test_backend.py#L108-L160) | 在子进程中创建箱体和平面，分别对两种数组模式执行十步测试。 |

稀疏工作树之外，只读补查了三段公开源码。它们的 Git blob 分别为 `5f485ccd82a74b2cd3329cf30ca5a43a0d2524e6`（入口）、`a12c7fbc6dcbdbd18eb35cc748e80bf3a34d6694`（场景）与 `3f188d848138e4a8242a8b6f20a73580c97f75e2`（刚体求解器）。 [静态解析范围](SOURCE_INDEX.md)
