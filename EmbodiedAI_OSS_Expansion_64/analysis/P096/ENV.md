# P096 环境与构建边界

实验运行于 Ubuntu 22.04.5 x86_64，使用 CPython 3.12.13 独立虚拟环境 `envs/P096/venv312`。源码检出和 Wheel 一起锁定 `4.2.0` 的 `de0e1b204e988a2a014e24dcf17883f272fc119c`。默认分支 `ecf86b6ba86381ff198e9fd12c91db9da798847e` 用于对照。原生验证使用 Wheel 附带的头文件和同版共享库，以及本机 GCC 12.3。 [默认分支快照](https://github.com/google-deepmind/mujoco/tree/ecf86b6ba86381ff198e9fd12c91db9da798847e) · [发行版](https://github.com/google-deepmind/mujoco/releases/tag/4.2.0) · [锁定依赖](../../labs/P096/requirements.lock)

```bash
bash labs/P096/verify.sh env
```

默认 CPython 3.12 入口是 `/home/ps/anaconda3/envs/lanyue-vla-dev/bin/python`。可通过 `P096_PYTHON` 指定现有的兼容解释器。已有已校验的 Wheel 目录时，可用 `P096_WHEELHOUSE` 指定。安装使用 PyPI 发行文件的 SHA-256，并执行 `pip check`。只改本项目环境。 [环境脚本](../../labs/P096/setup.sh)

本轮校验 `9` 个发行包，`pip check` 通过。大型 Wheel 使用 HTTP Range 分段下载，完整文件与 PyPI 摘要一致后放入本地 Wheel 目录。 [实际安装日志](../../runs/W49/P096/20261230T062743Z-published-runtime.7Lr4XG/environment.log) · [标准复跑日志](../../runs/W49/P096/20261230T063120Z-env.G6Nsju/stdout.log)

验证时设置 `MUJOCO_GL=disable` 与空的 `CUDA_VISIBLE_DEVICES`，NumPy 和 OpenMP 线程数设为 1。L1 只计算仿真状态，C++ 编译动作在单次运行目录生成验证程序。渲染、GPU 批量能力和实机接口在本轮范围之外。 [复跑脚本](../../labs/P096/verify.sh)

旧版试跑使用已存在的 MuJoCo 3.9.0，轮包对应 GitHub 发行提交 `237c17e48539b6c90bf90d3161547cbdcbfaa1e0`。旧版测试只用于环境迁移时的对照。 [旧版基线输出](../../runs/W49/P096/20261230T061854Z-runtime-baseline.OXaC27/stdout.log) · [旧版发行标签](https://github.com/google-deepmind/mujoco/releases/tag/3.9.0)
