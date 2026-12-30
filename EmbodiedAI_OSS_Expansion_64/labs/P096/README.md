# P096 MuJoCo CPU 实验

从增量工程根目录运行。环境脚本使用已锁定的 CPython 3.12 Linux x86_64 wheel。机器已有其他 Python 3.12 时，可通过 `P096_PYTHON` 指定。 [环境说明](../../analysis/P096/ENV.md)

```bash
for phase in env offline official upstream-test contract; do
  bash labs/P096/verify.sh "$phase" || break
done
```

单独阅读离线公式与负例，可在实验目录执行下面两条命令。

```bash
cd labs/P096
/usr/bin/python3 -B demo.py
/usr/bin/python3 -B -m unittest -v test_demo.py
```

`engine_trial.py` 用真实 MuJoCo 计算自由落体、接触法向力、摆杆能量和 MJCF/URDF 导入结果。`demo.cpp` 使用相同球模型，通过原生 C API 复核 `0.20 s` 的高度。所有场景由本实验生成。工具把指标与能量轨迹保存在 `runs/W49/P096/` 对应的运行目录。前台可用 Ctrl+C 停止。 [实验数据和判定](../../analysis/P096/EXPERIMENT.md)
