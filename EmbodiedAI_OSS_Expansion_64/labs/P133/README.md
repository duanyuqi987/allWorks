# P133 合成温度和 ROSA 只读代理

在增量工程根目录执行。先检查工具名策略、合成状态字段和系统 Humble 的回环采样。

```bash
bash scripts/run-check.sh P133 offline 30 -- unshare --user --map-root-user --net --kill-child /usr/bin/python3 -m unittest discover -v
bash scripts/run-check.sh P133 env 40 -- bash run-isolated.sh
```

私有 Python 依赖从固定解析记录安装，同时复用已核验的相同 wheel。

```bash
download_python=/home/ps/anaconda3/envs/lanyue-vla-dev/bin/python
"$download_python" labs/P133/plan-wheels.py runs/W61/P133/20261230T073114Z-build.RGkNrx/pip-plan.json
bash scripts/run-check.sh P133 build 680 -- env NO_PROXY=pypi.org,files.pythonhosted.org no_proxy=pypi.org,files.pythonhosted.org "$download_python" "$PWD/scripts/fetch-wheel-plan.py" "$PWD/envs/P133/wheel-plan.json"
bash scripts/run-check.sh P133 build 150 -- bash install-wheels.sh
```

直接读取与代理闭环都使用固定上游源码和合成传感器，代理端的模型行为由三项确定性的工具调用定义。

```bash
rosa_python="$PWD/envs/P133/venv/bin/python"
bash scripts/run-check.sh P133 env 70 -- bash run-isolated.sh env -u PYTHONPATH -u PYTHONHOME "$rosa_python" -B -s -m pip check
bash scripts/run-check.sh P133 official 100 -- bash run-isolated.sh "$rosa_python" -B -s check_rosa.py official
bash scripts/run-check.sh P133 contract 110 -- bash run-isolated.sh "$rosa_python" -B -s check_rosa.py contract
```

使用记录的选择器复跑原上游测试。 [原文命令和选择器](../../runs/W61/P133/20261230T073407Z-upstream-test.WCIyDw/argv.sh) [结果及范围](../../analysis/P133/EXPERIMENT.md)
