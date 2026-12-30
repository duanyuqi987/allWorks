# P098 dm_control CPU 实验

从增量工程根目录运行。`setup.sh` 使用锁定的公开发行包建立项目环境。机器已有其他 Python 3.12 时，可通过 `P098_PYTHON` 指定。 [环境说明](../../analysis/P098/ENV.md)

```bash
for phase in env offline official upstream-test contract; do
  bash labs/P098/verify.sh "$phase" || break
done
```

单独练习标准库任务协议。

```bash
cd labs/P098
/usr/bin/python3 -B demo.py
/usr/bin/python3 -B -m unittest -v test_demo.py
```

真实实验从官方 Control Suite 载入 `cartpole/balance`。`episode_traces.json` 包含固定开环动作、同种子重跑、异种子初态和零动作对照。`test_contract.py` 检查动作非法时的时钟和位置，确认物理未步进。每次运行产物保存在 `runs/W49/P098/` 的独立目录。前台可用 Ctrl+C 停止。 [观察、动作与奖励](../../analysis/P098/EXPERIMENT.md)
