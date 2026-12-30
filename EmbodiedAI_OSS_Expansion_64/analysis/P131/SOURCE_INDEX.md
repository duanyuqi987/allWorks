# P131 leggedrobotics/rsl_rl 上游源码入口

固定提交 `026172b0812488f79a937e567e883195624e36ff`，本次读取了 117 个实际检出文件。
Python 解析通过 62 个，失败 0 个。使用 Python 3.12.13。
本节是静态检查。执行官方案例、构建扩展和运行上游测试均以对应阶段的实测为准。

## 构建与环境清单

- [docs/requirements.txt](https://github.com/leggedrobotics/rsl_rl/blob/026172b0812488f79a937e567e883195624e36ff/docs/requirements.txt)
- [pyproject.toml](https://github.com/leggedrobotics/rsl_rl/blob/026172b0812488f79a937e567e883195624e36ff/pyproject.toml)
- [setup.py](https://github.com/leggedrobotics/rsl_rl/blob/026172b0812488f79a937e567e883195624e36ff/setup.py)

## 上游样例候选

当前检出范围内未发现。

## 上游测试候选

- [tests/__init__.py](https://github.com/leggedrobotics/rsl_rl/blob/026172b0812488f79a937e567e883195624e36ff/tests/__init__.py)
- [tests/algorithms/__init__.py](https://github.com/leggedrobotics/rsl_rl/blob/026172b0812488f79a937e567e883195624e36ff/tests/algorithms/__init__.py)
- [tests/algorithms/test_distillation.py](https://github.com/leggedrobotics/rsl_rl/blob/026172b0812488f79a937e567e883195624e36ff/tests/algorithms/test_distillation.py)
- [tests/algorithms/test_distributed.py](https://github.com/leggedrobotics/rsl_rl/blob/026172b0812488f79a937e567e883195624e36ff/tests/algorithms/test_distributed.py)
- [tests/algorithms/test_ppo.py](https://github.com/leggedrobotics/rsl_rl/blob/026172b0812488f79a937e567e883195624e36ff/tests/algorithms/test_ppo.py)
- [tests/algorithms/test_sac.py](https://github.com/leggedrobotics/rsl_rl/blob/026172b0812488f79a937e567e883195624e36ff/tests/algorithms/test_sac.py)
- [tests/conftest.py](https://github.com/leggedrobotics/rsl_rl/blob/026172b0812488f79a937e567e883195624e36ff/tests/conftest.py)
- [tests/extensions/__init__.py](https://github.com/leggedrobotics/rsl_rl/blob/026172b0812488f79a937e567e883195624e36ff/tests/extensions/__init__.py)
- [tests/extensions/test_rnd.py](https://github.com/leggedrobotics/rsl_rl/blob/026172b0812488f79a937e567e883195624e36ff/tests/extensions/test_rnd.py)
- [tests/extensions/test_symmetry.py](https://github.com/leggedrobotics/rsl_rl/blob/026172b0812488f79a937e567e883195624e36ff/tests/extensions/test_symmetry.py)
- [tests/models/__init__.py](https://github.com/leggedrobotics/rsl_rl/blob/026172b0812488f79a937e567e883195624e36ff/tests/models/__init__.py)
- [tests/models/test_cnn_model.py](https://github.com/leggedrobotics/rsl_rl/blob/026172b0812488f79a937e567e883195624e36ff/tests/models/test_cnn_model.py)

## 主要 Python 文件与入口符号

- [rsl_rl/algorithms/distillation.py](https://github.com/leggedrobotics/rsl_rl/blob/026172b0812488f79a937e567e883195624e36ff/rsl_rl/algorithms/distillation.py) · `Distillation`
- [rsl_rl/algorithms/ppo.py](https://github.com/leggedrobotics/rsl_rl/blob/026172b0812488f79a937e567e883195624e36ff/rsl_rl/algorithms/ppo.py) · `PPO`、`_normalize_advantages`
- [rsl_rl/algorithms/sac.py](https://github.com/leggedrobotics/rsl_rl/blob/026172b0812488f79a937e567e883195624e36ff/rsl_rl/algorithms/sac.py) · `SAC`、`_Batch`、`_BatchNormMode`、`_batch_norm_layers`、`_normalize_parameters`、`_to_floats`
- [rsl_rl/env/vec_env.py](https://github.com/leggedrobotics/rsl_rl/blob/026172b0812488f79a937e567e883195624e36ff/rsl_rl/env/vec_env.py) · `VecEnv`
- [rsl_rl/extensions/rnd.py](https://github.com/leggedrobotics/rsl_rl/blob/026172b0812488f79a937e567e883195624e36ff/rsl_rl/extensions/rnd.py) · `RandomNetworkDistillation`、`resolve_rnd_config`
- [rsl_rl/extensions/symmetry.py](https://github.com/leggedrobotics/rsl_rl/blob/026172b0812488f79a937e567e883195624e36ff/rsl_rl/extensions/symmetry.py) · `Symmetry`、`resolve_symmetry_config`
- [rsl_rl/models/cnn_model.py](https://github.com/leggedrobotics/rsl_rl/blob/026172b0812488f79a937e567e883195624e36ff/rsl_rl/models/cnn_model.py) · `CNNModel`、`QCNNModel`、`_TorchCNNModel`、`_OnnxCNNModel`
- [rsl_rl/models/mlp_model.py](https://github.com/leggedrobotics/rsl_rl/blob/026172b0812488f79a937e567e883195624e36ff/rsl_rl/models/mlp_model.py) · `MLPModel`、`QMLPModel`、`_TorchMLPModel`、`_OnnxMLPModel`
- [rsl_rl/models/rnn_model.py](https://github.com/leggedrobotics/rsl_rl/blob/026172b0812488f79a937e567e883195624e36ff/rsl_rl/models/rnn_model.py) · `RNNModel`、`_TorchGRUModel`、`_TorchLSTMModel`、`_OnnxRNNModel`
- [rsl_rl/modules/cnn.py](https://github.com/leggedrobotics/rsl_rl/blob/026172b0812488f79a937e567e883195624e36ff/rsl_rl/modules/cnn.py) · `CNN`、`_compute_padding`、`_compute_output_dim`
- [rsl_rl/modules/distribution.py](https://github.com/leggedrobotics/rsl_rl/blob/026172b0812488f79a937e567e883195624e36ff/rsl_rl/modules/distribution.py) · `Distribution`、`GaussianDistribution`、`HeteroscedasticGaussianDistribution`、`SquashedGaussianDistribution`、`BetaDistribution`、`_IdentityDeterministicOutput`
- [rsl_rl/modules/mlp.py](https://github.com/leggedrobotics/rsl_rl/blob/026172b0812488f79a937e567e883195624e36ff/rsl_rl/modules/mlp.py) · `MLP`、`ResidualMLP`、`_ResidualBlock`
