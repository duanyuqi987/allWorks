# P136 dimensionalOS/dimos 上游源码入口

固定提交 `be0d06888b9e1f16a7dca5035378fd767a2936c4`，本次读取了 160 个实际检出文件。
Python 解析通过 10 个，失败 0 个。使用 Python 3.12.13。
本节是静态检查。执行官方案例、构建扩展和运行上游测试均以对应阶段的实测为准。

## 构建与环境清单

- [.github/benchmark-analysis/pyproject.toml](https://github.com/dimensionalOS/dimos/blob/be0d06888b9e1f16a7dca5035378fd767a2936c4/.github/benchmark-analysis/pyproject.toml)
- [Cargo.toml](https://github.com/dimensionalOS/dimos/blob/be0d06888b9e1f16a7dca5035378fd767a2936c4/Cargo.toml)
- [examples/native-modules/rust/Cargo.toml](https://github.com/dimensionalOS/dimos/blob/be0d06888b9e1f16a7dca5035378fd767a2936c4/examples/native-modules/rust/Cargo.toml)
- [native/cpp/CMakeLists.txt](https://github.com/dimensionalOS/dimos/blob/be0d06888b9e1f16a7dca5035378fd767a2936c4/native/cpp/CMakeLists.txt)
- [native/cpp/tests/CMakeLists.txt](https://github.com/dimensionalOS/dimos/blob/be0d06888b9e1f16a7dca5035378fd767a2936c4/native/cpp/tests/CMakeLists.txt)
- [native/python/example/pyproject.toml](https://github.com/dimensionalOS/dimos/blob/be0d06888b9e1f16a7dca5035378fd767a2936c4/native/python/example/pyproject.toml)
- [native/python/graspgenx/pyproject.toml](https://github.com/dimensionalOS/dimos/blob/be0d06888b9e1f16a7dca5035378fd767a2936c4/native/python/graspgenx/pyproject.toml)
- [native/python/lerobot/pyproject.toml](https://github.com/dimensionalOS/dimos/blob/be0d06888b9e1f16a7dca5035378fd767a2936c4/native/python/lerobot/pyproject.toml)
- [packages/app/python/pyproject.toml](https://github.com/dimensionalOS/dimos/blob/be0d06888b9e1f16a7dca5035378fd767a2936c4/packages/app/python/pyproject.toml)
- [packages/dimos-agents/python/pyproject.toml](https://github.com/dimensionalOS/dimos/blob/be0d06888b9e1f16a7dca5035378fd767a2936c4/packages/dimos-agents/python/pyproject.toml)
- [packages/dimos-arms/python/pyproject.toml](https://github.com/dimensionalOS/dimos/blob/be0d06888b9e1f16a7dca5035378fd767a2936c4/packages/dimos-arms/python/pyproject.toml)
- [packages/dimos-astar/python/pyproject.toml](https://github.com/dimensionalOS/dimos/blob/be0d06888b9e1f16a7dca5035378fd767a2936c4/packages/dimos-astar/python/pyproject.toml)
- [packages/dimos-contracts/python/pyproject.toml](https://github.com/dimensionalOS/dimos/blob/be0d06888b9e1f16a7dca5035378fd767a2936c4/packages/dimos-contracts/python/pyproject.toml)
- [packages/dimos-control/python/pyproject.toml](https://github.com/dimensionalOS/dimos/blob/be0d06888b9e1f16a7dca5035378fd767a2936c4/packages/dimos-control/python/pyproject.toml)

## 上游样例候选

- [examples/camera_grayscale.py](https://github.com/dimensionalOS/dimos/blob/be0d06888b9e1f16a7dca5035378fd767a2936c4/examples/camera_grayscale.py)
- [examples/native-modules/demo_qos.py](https://github.com/dimensionalOS/dimos/blob/be0d06888b9e1f16a7dca5035378fd767a2936c4/examples/native-modules/demo_qos.py)
- [examples/native-modules/rust_ping_pong.py](https://github.com/dimensionalOS/dimos/blob/be0d06888b9e1f16a7dca5035378fd767a2936c4/examples/native-modules/rust_ping_pong.py)
- [examples/native-modules/rust_tf.py](https://github.com/dimensionalOS/dimos/blob/be0d06888b9e1f16a7dca5035378fd767a2936c4/examples/native-modules/rust_tf.py)
- [examples/rpc_calls.py](https://github.com/dimensionalOS/dimos/blob/be0d06888b9e1f16a7dca5035378fd767a2936c4/examples/rpc_calls.py)
- [examples/simplerobot/simplerobot.py](https://github.com/dimensionalOS/dimos/blob/be0d06888b9e1f16a7dca5035378fd767a2936c4/examples/simplerobot/simplerobot.py)
- [examples/simplerobot/vis.py](https://github.com/dimensionalOS/dimos/blob/be0d06888b9e1f16a7dca5035378fd767a2936c4/examples/simplerobot/vis.py)

## 上游测试候选

- [scripts/test_install.py](https://github.com/dimensionalOS/dimos/blob/be0d06888b9e1f16a7dca5035378fd767a2936c4/scripts/test_install.py)

## 主要 Python 文件与入口符号

- [conftest.py](https://github.com/dimensionalOS/dimos/blob/be0d06888b9e1f16a7dca5035378fd767a2936c4/conftest.py) · `_lcm_bucket`、`_has_ros`、`_is_macos`、`_arm_crash_dumps`、`pytest_sessionstart`、`pytest_ignore_collect`
- [scripts/g1_replay.py](https://github.com/dimensionalOS/dimos/blob/be0d06888b9e1f16a7dca5035378fd767a2936c4/scripts/g1_replay.py) · `load_trajectory`、`make_joint_state`、`main`
- [scripts/test_install.py](https://github.com/dimensionalOS/dimos/blob/be0d06888b9e1f16a7dca5035378fd767a2936c4/scripts/test_install.py) · `test_graph_smoke_check_runs_in_installed_project`
