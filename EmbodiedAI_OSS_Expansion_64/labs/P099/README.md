# P099 合成落体与 CPU 场景

在增量工程根目录执行离线模型和负例。示例球从 0.50 米高度落向平面，碰撞时按恢复系数修改速度。

```bash
bash scripts/run-check.sh P099 offline 30 -- unshare --user --map-root-user --net --kill-child /usr/bin/python3 -m unittest discover -v
bash scripts/run-check.sh P099 offline 30 -- unshare --user --map-root-user --net --kill-child /usr/bin/python3 demo.py
```

CPU 路径在私有目录读取固定提交，以本机 Python 3.12.13 和 PyTorch 2.8.0 为基础，依赖装入 `envs/P099/venv`。公开发行包由 PyPI 元数据选取并校验摘要。已有本机 wheel 后可直接执行源码补齐命令和离线安装命令。

```bash
download_python=/home/ps/anaconda3/envs/lanyue-vla-dev/bin/python
bash scripts/run-check.sh P099 build 480 -- bash fetch-source.sh
bash scripts/run-check.sh P099 build 1300 -- env NO_PROXY=pypi.org,files.pythonhosted.org no_proxy=pypi.org,files.pythonhosted.org "$download_python" "$PWD/scripts/fetch-wheel-plan.py" --pypi runtime-wheels.lock
bash scripts/run-check.sh P099 build 180 -- bash install-wheels.sh
```

以下命令只读复用该前缀和固定源码，并在独立网络命名空间内运行。CPU 双箱案例用几何基元，入门脚本另需其清单指定的 Franka 资产。结果由运行脚本写入 `runs/W49/P099/`。

```bash
prefix="$PWD/envs/P099/venv"
source_dir="$PWD/envs/P099/source"
bash scripts/run-check.sh P099 env 120 -- env P099_PYTHON_PREFIX="$prefix" P099_SOURCE_DIR="$source_dir" bash run-existing.sh probe.py
bash scripts/run-check.sh P099 official 600 -- env P099_PYTHON_PREFIX="$prefix" P099_SOURCE_DIR="$source_dir" bash run-existing.sh "$source_dir/examples/collision/contact_manifold.py" --steps 8
bash scripts/run-check.sh P099 contract 600 -- env P099_PYTHON_PREFIX="$prefix" P099_SOURCE_DIR="$source_dir" bash run-existing.sh runtime.py
bash scripts/run-check.sh P099 upstream-test 600 -- env P099_PYTHON_PREFIX="$prefix" P099_SOURCE_DIR="$source_dir" bash run-existing.sh -m pytest -q -c "$PWD/repos/P099/pyproject.toml" -o addopts= -p no:cacheprovider -p pytest_forked -p xdist.plugin -p pytest_timeout -p syrupy -m 'not (benchmarks or examples)' -n 0 --backend cpu "$source_dir/tests/core/test_backend.py" -k test_basic_sim_subprocess
```

[版本与结果](../../analysis/P099/EXPERIMENT.md)
