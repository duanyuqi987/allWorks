# P138 Physical-Intelligence/openpi 上游源码入口

固定提交 `215abfb217dbac7d5f1273282331b9b1866c0479`，本次读取了 105 个实际检出文件。
Python 解析通过 70 个，失败 0 个。使用 Python 3.12.13。
本节是静态检查。执行官方案例、构建扩展和运行上游测试均以对应阶段的实测为准。

## 构建与环境清单

- [examples/aloha_real/requirements.txt](https://github.com/Physical-Intelligence/openpi/blob/215abfb217dbac7d5f1273282331b9b1866c0479/examples/aloha_real/requirements.txt)
- [examples/aloha_sim/requirements.txt](https://github.com/Physical-Intelligence/openpi/blob/215abfb217dbac7d5f1273282331b9b1866c0479/examples/aloha_sim/requirements.txt)
- [examples/libero/requirements.txt](https://github.com/Physical-Intelligence/openpi/blob/215abfb217dbac7d5f1273282331b9b1866c0479/examples/libero/requirements.txt)
- [examples/simple_client/requirements.txt](https://github.com/Physical-Intelligence/openpi/blob/215abfb217dbac7d5f1273282331b9b1866c0479/examples/simple_client/requirements.txt)
- [packages/openpi-client/pyproject.toml](https://github.com/Physical-Intelligence/openpi/blob/215abfb217dbac7d5f1273282331b9b1866c0479/packages/openpi-client/pyproject.toml)
- [pyproject.toml](https://github.com/Physical-Intelligence/openpi/blob/215abfb217dbac7d5f1273282331b9b1866c0479/pyproject.toml)

## 上游样例候选

- [examples/aloha_real/constants.py](https://github.com/Physical-Intelligence/openpi/blob/215abfb217dbac7d5f1273282331b9b1866c0479/examples/aloha_real/constants.py)
- [examples/aloha_real/convert_aloha_data_to_lerobot.py](https://github.com/Physical-Intelligence/openpi/blob/215abfb217dbac7d5f1273282331b9b1866c0479/examples/aloha_real/convert_aloha_data_to_lerobot.py)
- [examples/aloha_real/env.py](https://github.com/Physical-Intelligence/openpi/blob/215abfb217dbac7d5f1273282331b9b1866c0479/examples/aloha_real/env.py)
- [examples/aloha_real/main.py](https://github.com/Physical-Intelligence/openpi/blob/215abfb217dbac7d5f1273282331b9b1866c0479/examples/aloha_real/main.py)
- [examples/aloha_real/real_env.py](https://github.com/Physical-Intelligence/openpi/blob/215abfb217dbac7d5f1273282331b9b1866c0479/examples/aloha_real/real_env.py)
- [examples/aloha_real/robot_utils.py](https://github.com/Physical-Intelligence/openpi/blob/215abfb217dbac7d5f1273282331b9b1866c0479/examples/aloha_real/robot_utils.py)
- [examples/aloha_real/video_display.py](https://github.com/Physical-Intelligence/openpi/blob/215abfb217dbac7d5f1273282331b9b1866c0479/examples/aloha_real/video_display.py)
- [examples/aloha_sim/env.py](https://github.com/Physical-Intelligence/openpi/blob/215abfb217dbac7d5f1273282331b9b1866c0479/examples/aloha_sim/env.py)
- [examples/aloha_sim/main.py](https://github.com/Physical-Intelligence/openpi/blob/215abfb217dbac7d5f1273282331b9b1866c0479/examples/aloha_sim/main.py)
- [examples/aloha_sim/saver.py](https://github.com/Physical-Intelligence/openpi/blob/215abfb217dbac7d5f1273282331b9b1866c0479/examples/aloha_sim/saver.py)
- [examples/convert_jax_model_to_pytorch.py](https://github.com/Physical-Intelligence/openpi/blob/215abfb217dbac7d5f1273282331b9b1866c0479/examples/convert_jax_model_to_pytorch.py)
- [examples/droid/compute_droid_nonidle_ranges.py](https://github.com/Physical-Intelligence/openpi/blob/215abfb217dbac7d5f1273282331b9b1866c0479/examples/droid/compute_droid_nonidle_ranges.py)

## 上游测试候选

当前检出范围内未发现。

## 主要 Python 文件与入口符号

- [scripts/compute_norm_stats.py](https://github.com/Physical-Intelligence/openpi/blob/215abfb217dbac7d5f1273282331b9b1866c0479/scripts/compute_norm_stats.py) · `RemoveStrings`、`create_torch_dataloader`、`create_rlds_dataloader`、`main`
- [scripts/serve_policy.py](https://github.com/Physical-Intelligence/openpi/blob/215abfb217dbac7d5f1273282331b9b1866c0479/scripts/serve_policy.py) · `EnvMode`、`Checkpoint`、`Default`、`Args`、`create_default_policy`、`create_policy`
- [scripts/train.py](https://github.com/Physical-Intelligence/openpi/blob/215abfb217dbac7d5f1273282331b9b1866c0479/scripts/train.py) · `init_logging`、`init_wandb`、`_load_weights_and_validate`、`init_train_state`、`train_step`、`main`
- [scripts/train_pytorch.py](https://github.com/Physical-Intelligence/openpi/blob/215abfb217dbac7d5f1273282331b9b1866c0479/scripts/train_pytorch.py) · `init_logging`、`init_wandb`、`setup_ddp`、`cleanup_ddp`、`set_seed`、`build_datasets`
- [scripts/train_test.py](https://github.com/Physical-Intelligence/openpi/blob/215abfb217dbac7d5f1273282331b9b1866c0479/scripts/train_test.py) · `test_train`
- [src/openpi/conftest.py](https://github.com/Physical-Intelligence/openpi/blob/215abfb217dbac7d5f1273282331b9b1866c0479/src/openpi/conftest.py) · `set_jax_cpu_backend_if_no_gpu`、`pytest_configure`
- [src/openpi/transforms.py](https://github.com/Physical-Intelligence/openpi/blob/215abfb217dbac7d5f1273282331b9b1866c0479/src/openpi/transforms.py) · `DataTransformFn`、`Group`、`CompositeTransform`、`compose`、`RepackTransform`、`InjectDefaultPrompt`
- [src/openpi/transforms_test.py](https://github.com/Physical-Intelligence/openpi/blob/215abfb217dbac7d5f1273282331b9b1866c0479/src/openpi/transforms_test.py) · `test_repack_transform`、`test_delta_actions`、`test_delta_actions_noop`、`test_absolute_actions`、`test_absolute_actions_noop`、`test_make_bool_mask`
- [src/openpi/models_pytorch/gemma_pytorch.py](https://github.com/Physical-Intelligence/openpi/blob/215abfb217dbac7d5f1273282331b9b1866c0479/src/openpi/models_pytorch/gemma_pytorch.py) · `PaliGemmaWithExpertModel`
- [src/openpi/models_pytorch/pi0_pytorch.py](https://github.com/Physical-Intelligence/openpi/blob/215abfb217dbac7d5f1273282331b9b1866c0479/src/openpi/models_pytorch/pi0_pytorch.py) · `get_safe_dtype`、`create_sinusoidal_pos_embedding`、`sample_beta`、`make_att_2d_masks`、`PI0Pytorch`
- [src/openpi/models_pytorch/preprocessing_pytorch.py](https://github.com/Physical-Intelligence/openpi/blob/215abfb217dbac7d5f1273282331b9b1866c0479/src/openpi/models_pytorch/preprocessing_pytorch.py) · `preprocess_observation_pytorch`
- [src/openpi/policies/aloha_policy.py](https://github.com/Physical-Intelligence/openpi/blob/215abfb217dbac7d5f1273282331b9b1866c0479/src/openpi/policies/aloha_policy.py) · `make_aloha_example`、`AlohaInputs`、`AlohaOutputs`、`_joint_flip_mask`、`_normalize`、`_unnormalize`
