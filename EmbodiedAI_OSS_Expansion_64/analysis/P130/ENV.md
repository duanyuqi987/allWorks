# P130 环境与隔离

| 项目 | 配置 |
| --- | --- |
| 上游提交 | `1eb6642e3f3fdfb7fb13a9794fd6a2dd93ea0e7d` |
| CPU 物理 | MuJoCo 4.2.0、CPython 3.12.13、NumPy 2.6.0，默认复用 P096 项目环境 |
| 原版 C++ 桥接 | GCC 12.3、MuJoCo 4.2.0 库、P032 Unitree SDK 固定提交 `be1afa825809fab7b0f1ebd42db6c25a6e080cdb` |
| DDS Python 客户端 | CPython 3.10、Unitree SDK2 Python 1.0.1 固定提交 `814556d15970dd2ecf1c9984e845ca02ab07e206`、CycloneDDS 0.10.2 |
| 模型与输出 | 原版 GO2、G1 模型在 `assets/P130/<提交>`，二进制和包在 `envs/P130`，原始证据在 `runs/W59/P130` |

`unshare --user --map-root-user --net` 为仿真创建独立网络命名空间，启动脚本核对命名空间、接口与路由，仅启用 `lo`。原版 C++ 桥接运行器额外核对实际接口，并使用 DDS domain 183。固定上游 Python 样例使用自己的 domain 1，在同样的回环隔离内执行。仿真无窗口、使用 CPU、关闭手柄输入。 [网络隔离脚本](../../labs/P130/inside-loopback.sh) · [环境证据](../../runs/W59/P130/20261230T072247Z-env.eEufgr/stdout.log) · [SDK 链接证据](../../runs/W59/P130/20261230T072248Z-build.xKLcpF/ldd.txt)

模型脚本从固定 Git 对象物化原文件并核对哈希。可通过 `P130_MUJOCO_PYTHON`、`P130_UNITREE_SDK` 和 `P130_SDK_PYTHON` 分别指定兼容的 MuJoCo 解释器、同提交 SDK 工作树和 Python DDS 解释器。Python SDK 源码归档和 CycloneDDS wheel 都在项目目录内按 SHA-256 核对。 [模型准备](../../labs/P130/prepare-models.sh) · [SDK 准备](../../labs/P130/prepare-sdk2py.sh) · [Python 依赖锁](../../labs/P130/sdk2py-requirements.lock)
