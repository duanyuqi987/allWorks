# P097 google-deepmind/mujoco_warp 上游源码入口

固定提交 `f2d09aeae2b6350805e04937d64735ff13b1d26c`，本次读取了 160 个实际检出文件。
Python 解析通过 106 个，失败 0 个。使用 Python 3.12.13。
本节是静态检查。执行官方案例、构建扩展和运行上游测试均以对应阶段的实测为准。

## 构建与环境清单

- [contrib/kernel_analyzer/package.json](https://github.com/google-deepmind/mujoco_warp/blob/f2d09aeae2b6350805e04937d64735ff13b1d26c/contrib/kernel_analyzer/package.json)
- [pyproject.toml](https://github.com/google-deepmind/mujoco_warp/blob/f2d09aeae2b6350805e04937d64735ff13b1d26c/pyproject.toml)

## 上游样例候选

当前检出范围内未发现。

## 上游测试候选

当前检出范围内未发现。

## 主要 Python 文件与入口符号

- [benchmarks/common.py](https://github.com/google-deepmind/mujoco_warp/blob/f2d09aeae2b6350805e04937d64735ff13b1d26c/benchmarks/common.py) · `git`、`uv_run`、`clone_if_needed`、`ensure_pinned_clone`
- [benchmarks/run.py](https://github.com/google-deepmind/mujoco_warp/blob/f2d09aeae2b6350805e04937d64735ff13b1d26c/benchmarks/run.py) · `_discover_benchmarks`、`_assemble_benchmark`、`_bm_flags`、`_run_benchmark`、`_view_benchmark`、`main`
- [benchmarks/sweep.py](https://github.com/google-deepmind/mujoco_warp/blob/f2d09aeae2b6350805e04937d64735ff13b1d26c/benchmarks/sweep.py) · `_discover_benchmarks`、`_assemble_benchmark`、`_run_benchmark`、`_sweep`、`main`
- [contrib/jax_unroll.py](https://github.com/google-deepmind/mujoco_warp/blob/f2d09aeae2b6350805e04937d64735ff13b1d26c/contrib/jax_unroll.py) · `warp_step`、`unroll`
- [contrib/render.py](https://github.com/google-deepmind/mujoco_warp/blob/f2d09aeae2b6350805e04937d64735ff13b1d26c/contrib/render.py) · `_load_ply_splats`、`_load_model`、`_save_rgb_from_packed`、`_save_depth`、`_rgb_image_from_packed`、`_depth_image_from_row`
- [mujoco_warp/conftest.py](https://github.com/google-deepmind/mujoco_warp/blob/f2d09aeae2b6350805e04937d64735ff13b1d26c/mujoco_warp/conftest.py) · `pytest_addoption`、`pytest_configure`
- [mujoco_warp/record.py](https://github.com/google-deepmind/mujoco_warp/blob/f2d09aeae2b6350805e04937d64735ff13b1d26c/mujoco_warp/record.py) · `_colorize_segmentation`、`_main`、`main`
- [mujoco_warp/testspeed.py](https://github.com/google-deepmind/mujoco_warp/blob/f2d09aeae2b6350805e04937d64735ff13b1d26c/mujoco_warp/testspeed.py) · `_dataclass_memory`、`_flatten_trace`、`_sum_trace`、`_print_trace`、`_print_table`、`_main`
- [mujoco_warp/viewer.py](https://github.com/google-deepmind/mujoco_warp/blob/f2d09aeae2b6350805e04937d64735ff13b1d26c/mujoco_warp/viewer.py) · `EngineOptions`、`_compile_step`、`_make_warp_step_fn`、`_make_c_step_fn`、`_main`、`main`
- [mujoco_warp/viewer_test.py](https://github.com/google-deepmind/mujoco_warp/blob/f2d09aeae2b6350805e04937d64735ff13b1d26c/mujoco_warp/viewer_test.py) · `ViewerTest`
- [benchmarks/kitchen/populate_scene.py](https://github.com/google-deepmind/mujoco_warp/blob/f2d09aeae2b6350805e04937d64735ff13b1d26c/benchmarks/kitchen/populate_scene.py) · `main`、`_load_from_menagerie`、`_menagerie_exists`、`_clone`
- [mujoco_warp/_src/block_cholesky.py](https://github.com/google-deepmind/mujoco_warp/blob/f2d09aeae2b6350805e04937d64735ff13b1d26c/mujoco_warp/_src/block_cholesky.py) · `solve_search_sums`、`create_newton_tile_func`、`_create_newton_decrement_func`、`create_blocked_cholesky_factorize_solve_func`、`_create_blocked_cholesky_augmented_factorize_solve_func`、`_create_blocked_cholesky_solve_func`
