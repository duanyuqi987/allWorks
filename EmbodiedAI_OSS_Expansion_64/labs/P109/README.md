# P109 厨房场景复跑

在增量工程根目录执行。离线用例仅用系统 Python。仿真和上游测试需要已安装 RoboCasa v0.2 的 `P109_PYTHON_PREFIX`、对应的原始厨房资产和宿主机 OverlayFS。默认前缀为本机 `/home/ps/anaconda3/envs/lanyue-vla-robocasa`。

```bash
prefix="${P109_PYTHON_PREFIX:-/home/ps/anaconda3/envs/lanyue-vla-robocasa}"
source_dir="$prefix/src/robocasa"
bash scripts/run-check.sh P109 offline 30 -- unshare --user --map-root-user --net --kill-child /usr/bin/python3 -m unittest discover -v
bash scripts/run-check.sh P109 env 60 -- bash setup.sh runtime.py env
bash scripts/run-check.sh P109 official 150 -- bash setup.sh runtime.py official
bash scripts/run-check.sh P109 contract 150 -- bash setup.sh runtime.py contract
bash scripts/run-check.sh P109 upstream-test 150 -- bash setup.sh "$source_dir/tests/test_asset_load_speed.py" --directory "$source_dir/robocasa/models/assets/fixtures/sinks/white_sink"
```

如果需要复核原确定性脚本的收集失败，可执行以下命令。预期退出码为 1。

```bash
bash scripts/run-check.sh P109 upstream-test 150 -- bash setup.sh -m unittest discover -s "$source_dir/tests" -p test_env_determinism.py -k test_randomized_cameras -v
```

结果落在 `runs/W52/P109/`。 `result.json` 记下实际运行提交、种子、任务语言、时钟与开度，`trajectory.json` 提供逐步关节轨迹。六步回合时限与任务是否成功独立记录。 [实验指标](../../analysis/P109/EXPERIMENT.md)
