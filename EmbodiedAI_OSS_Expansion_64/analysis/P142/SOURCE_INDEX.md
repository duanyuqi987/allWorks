# P142 huggingface/lerobot 上游源码入口

固定提交 `bba596a450a12705ae1641bd7e42354af137d54f`，本次读取了 160 个实际检出文件。
Python 解析通过 106 个，失败 0 个。使用 Python 3.12.13。
本节是静态检查。执行官方案例、构建扩展和运行上游测试均以对应阶段的实测为准。

## 构建与环境清单

- [Makefile](https://github.com/huggingface/lerobot/blob/bba596a450a12705ae1641bd7e42354af137d54f/Makefile)
- [pyproject.toml](https://github.com/huggingface/lerobot/blob/bba596a450a12705ae1641bd7e42354af137d54f/pyproject.toml)

## 上游样例候选

- [examples/backward_compatibility/replay.py](https://github.com/huggingface/lerobot/blob/bba596a450a12705ae1641bd7e42354af137d54f/examples/backward_compatibility/replay.py)
- [examples/dataset/convert_rabc_progress_to_scores.py](https://github.com/huggingface/lerobot/blob/bba596a450a12705ae1641bd7e42354af137d54f/examples/dataset/convert_rabc_progress_to_scores.py)
- [examples/dataset/create_score_videos.py](https://github.com/huggingface/lerobot/blob/bba596a450a12705ae1641bd7e42354af137d54f/examples/dataset/create_score_videos.py)
- [examples/dataset/load_lerobot_dataset.py](https://github.com/huggingface/lerobot/blob/bba596a450a12705ae1641bd7e42354af137d54f/examples/dataset/load_lerobot_dataset.py)
- [examples/dataset/slurm_compute_rabc.py](https://github.com/huggingface/lerobot/blob/bba596a450a12705ae1641bd7e42354af137d54f/examples/dataset/slurm_compute_rabc.py)
- [examples/dataset/use_dataset_image_transforms.py](https://github.com/huggingface/lerobot/blob/bba596a450a12705ae1641bd7e42354af137d54f/examples/dataset/use_dataset_image_transforms.py)
- [examples/dataset/use_dataset_tools.py](https://github.com/huggingface/lerobot/blob/bba596a450a12705ae1641bd7e42354af137d54f/examples/dataset/use_dataset_tools.py)
- [examples/flux3/export_base.py](https://github.com/huggingface/lerobot/blob/bba596a450a12705ae1641bd7e42354af137d54f/examples/flux3/export_base.py)
- [examples/isaac_teleop_to_so101/__init__.py](https://github.com/huggingface/lerobot/blob/bba596a450a12705ae1641bd7e42354af137d54f/examples/isaac_teleop_to_so101/__init__.py)
- [examples/isaac_teleop_to_so101/common.py](https://github.com/huggingface/lerobot/blob/bba596a450a12705ae1641bd7e42354af137d54f/examples/isaac_teleop_to_so101/common.py)
- [examples/isaac_teleop_to_so101/override_reset_pose.py](https://github.com/huggingface/lerobot/blob/bba596a450a12705ae1641bd7e42354af137d54f/examples/isaac_teleop_to_so101/override_reset_pose.py)
- [examples/isaac_teleop_to_so101/record.py](https://github.com/huggingface/lerobot/blob/bba596a450a12705ae1641bd7e42354af137d54f/examples/isaac_teleop_to_so101/record.py)

## 上游测试候选

- [tests/__init__.py](https://github.com/huggingface/lerobot/blob/bba596a450a12705ae1641bd7e42354af137d54f/tests/__init__.py)
- [tests/annotations/__init__.py](https://github.com/huggingface/lerobot/blob/bba596a450a12705ae1641bd7e42354af137d54f/tests/annotations/__init__.py)
- [tests/annotations/_helpers.py](https://github.com/huggingface/lerobot/blob/bba596a450a12705ae1641bd7e42354af137d54f/tests/annotations/_helpers.py)
- [tests/annotations/conftest.py](https://github.com/huggingface/lerobot/blob/bba596a450a12705ae1641bd7e42354af137d54f/tests/annotations/conftest.py)
- [tests/annotations/run_e2e_smoke.py](https://github.com/huggingface/lerobot/blob/bba596a450a12705ae1641bd7e42354af137d54f/tests/annotations/run_e2e_smoke.py)
- [tests/annotations/test_frames.py](https://github.com/huggingface/lerobot/blob/bba596a450a12705ae1641bd7e42354af137d54f/tests/annotations/test_frames.py)
- [tests/annotations/test_modules.py](https://github.com/huggingface/lerobot/blob/bba596a450a12705ae1641bd7e42354af137d54f/tests/annotations/test_modules.py)
- [tests/annotations/test_pipeline_recipe_render.py](https://github.com/huggingface/lerobot/blob/bba596a450a12705ae1641bd7e42354af137d54f/tests/annotations/test_pipeline_recipe_render.py)
- [tests/annotations/test_validator.py](https://github.com/huggingface/lerobot/blob/bba596a450a12705ae1641bd7e42354af137d54f/tests/annotations/test_validator.py)
- [tests/annotations/test_vlm_client.py](https://github.com/huggingface/lerobot/blob/bba596a450a12705ae1641bd7e42354af137d54f/tests/annotations/test_vlm_client.py)
- [tests/annotations/test_writer.py](https://github.com/huggingface/lerobot/blob/bba596a450a12705ae1641bd7e42354af137d54f/tests/annotations/test_writer.py)
- [tests/cameras/test_opencv.py](https://github.com/huggingface/lerobot/blob/bba596a450a12705ae1641bd7e42354af137d54f/tests/cameras/test_opencv.py)

## 主要 Python 文件与入口符号

- [scripts/ci/benchmark_matrix.py](https://github.com/huggingface/lerobot/blob/bba596a450a12705ae1641bd7e42354af137d54f/scripts/ci/benchmark_matrix.py) · `image_hash`、`with_defaults`、`load_entries`、`main`
- [scripts/ci/check_sim_parity.py](https://github.com/huggingface/lerobot/blob/bba596a450a12705ae1641bd7e42354af137d54f/scripts/ci/check_sim_parity.py) · `check`、`main`
- [scripts/ci/convert_libero_init_states.py](https://github.com/huggingface/lerobot/blob/bba596a450a12705ae1641bd7e42354af137d54f/scripts/ci/convert_libero_init_states.py) · `main`
- [scripts/ci/parse_eval_metrics.py](https://github.com/huggingface/lerobot/blob/bba596a450a12705ae1641bd7e42354af137d54f/scripts/ci/parse_eval_metrics.py) · `_safe_float`、`_safe_int`、`_extract_metrics`、`main`
- [scripts/ci/patch_libero_runtime.py](https://github.com/huggingface/lerobot/blob/bba596a450a12705ae1641bd7e42354af137d54f/scripts/ci/patch_libero_runtime.py) · `main`
- [scripts/ci/run_sim_benchmark.py](https://github.com/huggingface/lerobot/blob/bba596a450a12705ae1641bd7e42354af137d54f/scripts/ci/run_sim_benchmark.py) · `run`、`main`
