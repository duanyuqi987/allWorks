# P104 Drake 环境

实际运行工作站为 Ubuntu 22.04.5 x86_64，系统 Python 3.10.12，glibc 2.35。上游列出 `v1.51.1` 是最后一个支持 Ubuntu 22.04 的 Drake 版本，PyPI 发布了 CPython 3.10 对应的 `manylinux_2_34_x86_64` wheel。库索引保留固定源码提交，运行时发行版单独锁定为 `drake==1.51.1`。 [工作站记录](../../reports/00_env.md) · [支持截止版本](https://drake.mit.edu/release_notes/end_of_support.html) · [Drake 1.51.1 发布文件](https://pypi.org/project/drake/1.51.1/#files)

| 项目 | 选用配置 |
| --- | --- |
| 环境位置 | `envs/P104/venv`，使用 `/usr/bin/python3 -m venv` |
| 依赖输入 | `cache/P104/wheels` 中的 PyPI wheel，安装要求 SHA-256 一致 |
| 运行设备 | CPU，网络命名空间隔离，无真机 |
| 绘图后端 | 如运行上游平面可视化示例，使用 Matplotlib `Agg` |
| 求解器 | `OsqpSolver`，在 SDK 案例中求解单变量带界二次规划 |

`v1.51.1` 的 PyPI 元数据在此平台上声明 `Mosek==11.1.2`。教学安装从明确列出的 wheel 白名单取包，OSQP 场景不需 MOSEK 及其许可证。该有意裁剪需要和完整环境检查区分，当前版本在线文档所说的 MOSEK extra 与 `v1.51.1` wheel 的元数据并不相同。 [实际包锁](../../labs/P104/requirements.lock) · [v1.51.1 元数据](https://pypi.org/pypi/drake/1.51.1/json) · [Drake 安装说明](https://drake.mit.edu/pip.html)

```bash
cd /media/ps/lanyuebot/ThirdWorks/allWorks/EmbodiedAI_OSS_Expansion_64
bash labs/P104/setup.sh --fetch
bash labs/P104/setup.sh
```

`--fetch` 用于从 PyPI 补缓存，缓存已齐时直接执行第二条。两条均仅写项目虚拟环境和缓存。 [实验复跑](EXPERIMENT.md)
