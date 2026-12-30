# P098 环境与依赖

CPU 运行环境使用 CPython 3.12 和项目虚拟环境 `envs/P098/venv312`。锁定 `dm_control 1.0.54`、MuJoCo `4.2.0` 以及发行包声明的运行依赖。GitHub 的 `1.0.54` 与本次查询的 `main` 都指向 `45eab8c8187dcc87cb460cceb336c6da6a363226`。 [官方标签](https://github.com/google-deepmind/dm_control/tree/45eab8c8187dcc87cb460cceb336c6da6a363226) · [PyPI 发行](https://pypi.org/project/dm-control/1.0.54/) · [依赖锁](../../labs/P098/requirements.lock)

```bash
bash labs/P098/verify.sh env
```

`labmaze 1.0.6` 的 Linux x86_64 公开 Wheel 覆盖 CPython 3.12。用 CPython 3.13 解析依赖时在该包处受阻，已改用本机 CPython 3.12.13。其他机器可通过 `P098_PYTHON` 指定 3.12 解释器，通过 `P098_WHEELHOUSE` 指定已下载 Wheel 目录。安装核对发行 SHA-256 后执行 `pip check`。 [最初解析失败](../../envs/P098/wheel-download.log) · [Labmaze 发行文件](https://pypi.org/project/labmaze/1.0.6/#files) · [环境脚本](../../labs/P098/setup.sh)

本轮校验并安装 `26` 个发行包，`pip check` 通过。`numpy 2.6.0` 下原版 `dm_control/mujoco/index.py` 有数组 `shape` 赋值的弃用提示。本次执行的官方案例、原始用例与课程契约均通过。 [实际安装日志](../../runs/W49/P098/20261230T063005Z-published-runtime.0yM0Pk/environment.log) · [标准复跑日志](../../runs/W49/P098/20261230T063120Z-env.jPvgEv/stdout.log) · [提示原文](../../runs/W49/P098/20261230T063122Z-contract.bH5EEp/stderr.log)

`MUJOCO_GL=disable` 时只运行物理和任务 API。样例的动作、观察和奖励需要 CPU 数值库，浏览器、viewer 和像素观察不参与该验证。MuJoCo 由同一项目环境加载。 [复跑脚本](../../labs/P098/verify.sh)

旧版基线来自只读的原课程 P023 项目环境，运行时为 `dm_control 1.0.20` 和 MuJoCo `3.1.6`。`dm_control 1.0.20` 的 GitHub 发行提交为 `ed424509c0a0e8ddf7a43824924de483026ad9cc`。 [旧版基线输出](../../runs/W49/P098/20261230T061854Z-runtime-baseline.vW9Lzl/stdout.log) · [旧版发行标签](https://github.com/google-deepmind/dm_control/tree/ed424509c0a0e8ddf7a43824924de483026ad9cc)
