# P099 Genesis-Embodied-AI/genesis-world 上游源码入口

固定提交 `c5c7499ed91fb41123d6414afdc6cc32433cb3a4`，本次读取了 160 个实际检出文件。
Python 解析通过 145 个，失败 0 个。使用 Python 3.12.13。
本节是静态检查。执行官方案例、构建扩展和运行上游测试均以对应阶段的实测为准。

## 构建与环境清单

- [pyproject.toml](https://github.com/Genesis-Embodied-AI/genesis-world/blob/c5c7499ed91fb41123d6414afdc6cc32433cb3a4/pyproject.toml)

## 上游样例候选

- [examples/collision/contact_manifold.py](https://github.com/Genesis-Embodied-AI/genesis-world/blob/c5c7499ed91fb41123d6414afdc6cc32433cb3a4/examples/collision/contact_manifold.py)
- [examples/collision/contype.py](https://github.com/Genesis-Embodied-AI/genesis-world/blob/c5c7499ed91fb41123d6414afdc6cc32433cb3a4/examples/collision/contype.py)
- [examples/collision/pyramid.py](https://github.com/Genesis-Embodied-AI/genesis-world/blob/c5c7499ed91fb41123d6414afdc6cc32433cb3a4/examples/collision/pyramid.py)
- [examples/collision/tower.py](https://github.com/Genesis-Embodied-AI/genesis-world/blob/c5c7499ed91fb41123d6414afdc6cc32433cb3a4/examples/collision/tower.py)
- [examples/coupling/cloth_attached_to_rigid.py](https://github.com/Genesis-Embodied-AI/genesis-world/blob/c5c7499ed91fb41123d6414afdc6cc32433cb3a4/examples/coupling/cloth_attached_to_rigid.py)
- [examples/coupling/cloth_on_rigid.py](https://github.com/Genesis-Embodied-AI/genesis-world/blob/c5c7499ed91fb41123d6414afdc6cc32433cb3a4/examples/coupling/cloth_on_rigid.py)
- [examples/coupling/cut_dragon.py](https://github.com/Genesis-Embodied-AI/genesis-world/blob/c5c7499ed91fb41123d6414afdc6cc32433cb3a4/examples/coupling/cut_dragon.py)
- [examples/coupling/fem_cube_linked_with_arm.py](https://github.com/Genesis-Embodied-AI/genesis-world/blob/c5c7499ed91fb41123d6414afdc6cc32433cb3a4/examples/coupling/fem_cube_linked_with_arm.py)
- [examples/coupling/flush_cubes.py](https://github.com/Genesis-Embodied-AI/genesis-world/blob/c5c7499ed91fb41123d6414afdc6cc32433cb3a4/examples/coupling/flush_cubes.py)
- [examples/coupling/grasp_soft_cube.py](https://github.com/Genesis-Embodied-AI/genesis-world/blob/c5c7499ed91fb41123d6414afdc6cc32433cb3a4/examples/coupling/grasp_soft_cube.py)
- [examples/coupling/rigid_mpm_attachment.py](https://github.com/Genesis-Embodied-AI/genesis-world/blob/c5c7499ed91fb41123d6414afdc6cc32433cb3a4/examples/coupling/rigid_mpm_attachment.py)
- [examples/coupling/sand_wheel.py](https://github.com/Genesis-Embodied-AI/genesis-world/blob/c5c7499ed91fb41123d6414afdc6cc32433cb3a4/examples/coupling/sand_wheel.py)

## 上游测试候选

- [tests/__init__.py](https://github.com/Genesis-Embodied-AI/genesis-world/blob/c5c7499ed91fb41123d6414afdc6cc32433cb3a4/tests/__init__.py)
- [tests/benchmarks/__init__.py](https://github.com/Genesis-Embodied-AI/genesis-world/blob/c5c7499ed91fb41123d6414afdc6cc32433cb3a4/tests/benchmarks/__init__.py)
- [tests/benchmarks/test_rigid.py](https://github.com/Genesis-Embodied-AI/genesis-world/blob/c5c7499ed91fb41123d6414afdc6cc32433cb3a4/tests/benchmarks/test_rigid.py)
- [tests/conftest.py](https://github.com/Genesis-Embodied-AI/genesis-world/blob/c5c7499ed91fb41123d6414afdc6cc32433cb3a4/tests/conftest.py)
- [tests/core/__init__.py](https://github.com/Genesis-Embodied-AI/genesis-world/blob/c5c7499ed91fb41123d6414afdc6cc32433cb3a4/tests/core/__init__.py)
- [tests/core/conftest.py](https://github.com/Genesis-Embodied-AI/genesis-world/blob/c5c7499ed91fb41123d6414afdc6cc32433cb3a4/tests/core/conftest.py)
- [tests/core/test_backend.py](https://github.com/Genesis-Embodied-AI/genesis-world/blob/c5c7499ed91fb41123d6414afdc6cc32433cb3a4/tests/core/test_backend.py)
- [tests/core/test_bvh.py](https://github.com/Genesis-Embodied-AI/genesis-world/blob/c5c7499ed91fb41123d6414afdc6cc32433cb3a4/tests/core/test_bvh.py)
- [tests/core/test_entity_spec.py](https://github.com/Genesis-Embodied-AI/genesis-world/blob/c5c7499ed91fb41123d6414afdc6cc32433cb3a4/tests/core/test_entity_spec.py)
- [tests/core/test_misc.py](https://github.com/Genesis-Embodied-AI/genesis-world/blob/c5c7499ed91fb41123d6414afdc6cc32433cb3a4/tests/core/test_misc.py)
- [tests/core/test_quadrants.py](https://github.com/Genesis-Embodied-AI/genesis-world/blob/c5c7499ed91fb41123d6414afdc6cc32433cb3a4/tests/core/test_quadrants.py)
- [tests/core/test_recorders.py](https://github.com/Genesis-Embodied-AI/genesis-world/blob/c5c7499ed91fb41123d6414afdc6cc32433cb3a4/tests/core/test_recorders.py)

## 主要 Python 文件与入口符号

- [.github/workflows/scripts/alarm.py](https://github.com/Genesis-Embodied-AI/genesis-world/blob/c5c7499ed91fb41123d6414afdc6cc32433cb3a4/.github/workflows/scripts/alarm.py) · `config_params_str_to_fdict`、`merge_string_tuples`、`SortKey`、`parse_results_files`、`fmt_num`、`Alarm`
- [.github/workflows/scripts/guidelines_bot.py](https://github.com/Genesis-Embodied-AI/genesis-world/blob/c5c7499ed91fb41123d6414afdc6cc32433cb3a4/.github/workflows/scripts/guidelines_bot.py) · `Severity`、`Outcome`、`Violation`、`Verdict`、`gh`、`gh_json`
- [.github/workflows/scripts/plot_benchmarks.py](https://github.com/Genesis-Embodied-AI/genesis-world/blob/c5c7499ed91fb41123d6414afdc6cc32433cb3a4/.github/workflows/scripts/plot_benchmarks.py) · `BenchmarkRun`、`RunCache`、`SeriesPoint`、`_parse_iso_utc`、`_format_benchmark_label`、`_canonical_benchmark_key`
