# P109 环境

| 用途 | 固定版本及条件 |
| --- | --- |
| 源码分析 | RoboCasa365 1.0.1，`8471065f52d088a0070d310c0d6ed599d099089e`。依赖清单固定 NumPy 2.2.5、Numba 0.61.2、SciPy 1.15.3、MuJoCo 3.3.1。上游 README 标注对应资产约 10 GB。该组合尚无运行证据。 |
| 本机 CPU 实跑 | 现有 Python 3.10.20 环境包含 RoboCasa v0.2、Robosuite v1.5.0、MuJoCo 3.2.6、NumPy 1.23.3、Numba 0.56.4、SciPy 1.10.1，以及 v0.2 厨房资产。 `v0.2` 本地源码与上游标签对齐到 `756598a5be52e052339bb2d957426e39015c2afb`。 |

[固定提交的依赖](https://github.com/robocasa/robocasa/blob/8471065f52d088a0070d310c0d6ed599d099089e/setup.py#L18-L43) · [365 资产说明](https://github.com/robocasa/robocasa/blob/8471065f52d088a0070d310c0d6ed599d099089e/README.md#L65-L68) · [运行依赖记录](../../envs/P109/runtime.lock.json) · [版本探针](../../runs/W52/P109/20261230T064932Z-env.tyhnrI/result.json)

`setup.sh` 在私有网络和挂载命名空间内只读挂载 Conda 前缀，对 RoboCasa 资产目录追加单次运行的 OverlayFS。下层是只读的现有资产，上层只接收该回合生成的临时 MJCF。日志记录真实挂载和入口参数。相机、渲染、网络均关闭，缓存与临时目录均位于本次运行目录。 [挂载记录](../../runs/W52/P109/20261230T065247Z-official.TO04tP/mounts.txt)

[按阶段运行](../../labs/P109/README.md)
