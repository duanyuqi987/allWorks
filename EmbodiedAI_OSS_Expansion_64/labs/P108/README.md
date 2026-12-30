# P108 动作接口和回放复跑

在增量工程根目录执行。离线用例仅用系统 Python。其余命令需要 `P108_PYTHON_PREFIX` 指定的已安装 Robosuite v1.5.0 前缀，默认使用本机 `/home/ps/anaconda3/envs/lanyue-vla-robocasa`。环境探针核对 Git 安装提交和 MuJoCo 版本。

```bash
bash scripts/run-check.sh P108 offline 30 -- unshare --user --map-root-user --net --kill-child /usr/bin/python3 -m unittest discover -v
bash scripts/run-check.sh P108 env 60 -- bash setup.sh runtime.py env
bash scripts/run-check.sh P108 official 150 -- bash setup.sh runtime.py official
bash scripts/run-check.sh P108 contract 150 -- bash setup.sh runtime.py contract
bash scripts/run-check.sh P108 upstream-test 150 -- bash setup.sh ../../repos/P108/tests/test_environments/test_action_playback.py
```

每条命令输出独立的 `runs/W52/P108/` 路径。查看 `result.json` 的 `runtime_commit` 判定实际运行版本。 `trajectory.json` 包含动作、上下限和状态。六步后 `done=true` 表示到达本次回合时限，`task_success` 独立记录放置结果。 [实验指标](../../analysis/P108/EXPERIMENT.md)
