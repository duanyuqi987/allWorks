# P099 环境

目标源码声明 Python 3.12 至 3.14、`quadrants==1.6.0`、`pydantic>=2.13.0`、`trimesh>=5.0.0` 及实际运行所需的原生扩展。主检出为稀疏树。 [上游声明](https://github.com/Genesis-Embodied-AI/genesis-world/blob/c5c7499ed91fb41123d6414afdc6cc32433cb3a4/pyproject.toml#L5-L81)

首轮只读探测现有的 Python 3.12.13，发现 PyTorch 2.8.0+cu128 已在，但缺少 Genesis、Quadrants、Pydantic 与 Trimesh。两个 CPU 官方样例均在导入阶段停止。上游测试选择器另因未安装 pytest 停止。 [探针](../../runs/W49/P099/20261230T065654Z-env.TiQb73/stdout.log) [双箱案例](../../runs/W49/P099/20261230T065654Z-official.wmJGt5/stderr.log) [CPU 后端测试](../../runs/W49/P099/20261230T065731Z-upstream-test.BEQmZ1/stderr.log)

公共 PyPI 元数据显示 1.7.0 的 Genesis 发行 wheel 为 82,346,760 B，适配 CPython 3.12/Linux x86_64 的 Quadrants 1.6.0 为 40,860,726 B。发行 wheel 的源码关系取决于发布标签和具体文件校验。 [Genesis 元数据](../../envs/P099/genesis-1.7.0-pypi.json) [Quadrants 元数据](../../envs/P099/quadrants-1.6.0-pypi.json) [固定的发行包计划](../../labs/P099/wheels.lock)

已在项目私有目录补齐同一固定提交下的 Genesis 包、CPU 案例和相关测试源码。再次运行原双箱场景时，Python 已从该提交进入 `genesis/__init__.py`，随后停在 `import quadrants`。PyPI 的 `v1.7.0` 标签为 `1b0fa6340ec76f0b711b880cb9fc2cf4925807a6`，固定主提交在该标签之后。CPU 入门脚本在两个提交的 Git blob 均为 `0596dccbd34bf12c22aa13ff9d5a5293fd466e0d`，主提交的源包优先用于后续 CPU 运行。 [私有源码补齐](../../runs/W49/P099/20261230T070118Z-build.CxmoaQ/stdout.log) [固定提交进程证据](../../runs/W49/P099/20261230T070234Z-official.Dtr8MM/stderr.log)

CPU 运行锁按项目私有虚拟环境记录，复用基础解释器中的 PyTorch 与 NumPy；源码由固定提交检出，因此可以从源码运行。Quadrants 1.6.0 的 CPython 3.12 wheel 已通过 PyPI 摘要校验。在配置好的独立前缀中，Quadrants CPU 后端以 x64 启动，仿真字段写入和读出整数 7。 [锁定包](../../labs/P099/runtime-wheels.lock) [Quadrants 发行包校验](../../runs/W49/P099/20261230T065746Z-build.FIeNG0/wheels/quadrants-1.6.0-cp312-cp312-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl/assets.sha256) [CPU 字段探测](../../runs/W49/P099/20261230T070832Z-env.p1q6Y5/stdout.log)

私有虚拟环境通过固定 wheel 离线补齐后，导入探针从固定检出加载 `genesis` 1.7.0，读取 Quadrants 1.6.0、Pydantic 2.14.4 和 Trimesh 5.2.6。CPU 物理选例使用本机 PyTorch 2.8.0+cu128 的 CPU 功能。 [安装日志](../../runs/W49/P099/20261230T071028Z-build.qvKekY/stdout.log) [实跑源码路径](../../runs/W49/P099/20261230T071035Z-env.ColysN/stdout.log) [只读挂载](../../runs/W49/P099/20261230T071035Z-env.ColysN/mounts.txt)

最终对 71 个固定发行 wheel 核验了 SHA-256 与隔离环境的版本。测试插件同样通过固定 wheel 离线安装。 [运行锁](../../envs/P099/runtime.lock.json) [wheel SHA-256](../../envs/P099/wheels.sha256) [最终环境探针](../../runs/W49/P099/20261230T071506Z-env.a7uzdw/stdout.log)
