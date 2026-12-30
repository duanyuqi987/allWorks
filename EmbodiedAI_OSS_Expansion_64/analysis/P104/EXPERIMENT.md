# P104 Drake 实验

## 方法与通过条件

L0 用 `m=1 kg`、`l=0.5 m`、`g=9.81 m/s²`、零阻尼、零外力矩以及初始 `[0.3 rad, 0 rad/s]`。相同 2 秒时窗内比较 20 ms 与 5 ms 两种时步。预期更细时步降低相对初始能量的最大偏差，平衡点静止且零步长被拒绝。 [课程入口](../../labs/P104/README.md)

L1 以 0.1 ms 半隐式欧拉轨迹为课程数值参照，对照 `PendulumPlant` 在 1 秒处的状态。角度与角速度分别使用 `1e-4 rad` 和 `1e-4 rad/s` 的容差。`AutoDiffXd` 返回对角度、角速度与力矩三列偏导，检查与公式的最大差异不超过 `1e-12`。有界控制量的目标为 `0.4 N·m`，可行范围为 `[-0.2, 0.2] N·m`，OSQP 解应在 `0.2 N·m` 附近。 [SDK 对照](../../labs/P104/optional_upstream/sdk_demo.py)

上游原生例子通过 `Parser` 导入 `Pendulum.urdf` 并执行无头平面模拟，官方测试单独用 `pendulum_test.py`。Python 样例和测试取自 `refs/tags/v1.51.1`，解析到 `778ac9e2147ae4b9053db8489196f9d38cd5d9ad`。已用公开 Git blob 和原始文件字节双重核验。多体接触、全套轨迹优化和实时闭环超出此次实验范围。 [发布源码证据](../../runs/W51/P104/20261230T062827Z-official-release.WW4MOB/source-evidence.json)

## 从增量目录执行

```bash
cd /media/ps/lanyuebot/ThirdWorks/allWorks/EmbodiedAI_OSS_Expansion_64
bash scripts/run-check.sh P104 offline 30 -- /usr/bin/python3 demo.py
bash scripts/run-check.sh P104 contract 30 -- /usr/bin/python3 -m unittest -v
bash scripts/run-check.sh P104 env 120 -- unshare --user --map-root-user --net --kill-child \
  bash "$PWD/labs/P104/setup.sh"
bash scripts/run-check.sh P104 official 90 -- unshare --user --map-root-user --net --kill-child \
  "$PWD/envs/P104/venv/bin/python" -m optional_upstream.sdk_demo
bash scripts/run-check.sh P104 official 90 -- unshare --user --map-root-user --net --kill-child bash -euc '
  export MPLBACKEND=Agg MPLCONFIGDIR="$EW_RUN_DIR/mpl"
  "$EW_ROOT/envs/P104/venv/bin/python" \
    "$EW_REPO/bindings/pydrake/examples/multibody/run_planar_scenegraph_visualizer.py" --duration 0.1
'
bash scripts/run-check.sh P104 upstream-test 90 -- unshare --user --map-root-user --net --kill-child bash -euc '
  "$EW_ROOT/envs/P104/venv/bin/python" -m unittest discover -v \
    -s "$EW_REPO/bindings/pydrake/examples/test" -p pendulum_test.py
'
```

前台可用 Ctrl+C 停止。环境阶段使用已缓存的带散列 wheel。每次调用记录独立输出、退出码和对应源码提交。 [环境](ENV.md)

若正式工作树尚未就绪，可直接复跑与发行 wheel 匹配的缓存样例。

```bash
release="$PWD/cache/P104/release-v1.51.1"
env -u PYTHONPATH -u PYTHONHOME PYTHONNOUSERSITE=1 PYTHONDONTWRITEBYTECODE=1 \
  MPLBACKEND=Agg MPLCONFIGDIR="$PWD/cache/P104/mpl" \
  unshare --user --map-root-user --net --kill-child envs/P104/venv/bin/python \
  "$release/bindings/pydrake/examples/multibody/run_planar_scenegraph_visualizer.py" --duration 0.1
env -u PYTHONPATH -u PYTHONHOME PYTHONNOUSERSITE=1 PYTHONDONTWRITEBYTECODE=1 \
  unshare --user --map-root-user --net --kill-child envs/P104/venv/bin/python -m unittest discover -v \
  -s "$release/bindings/pydrake/examples/test" -p pendulum_test.py
```

## 测量

| 阶段 | 实测结果 | 原始证据 |
| --- | --- | --- |
| L0 | 粗时步最大能量偏差 `0.0100891006 J`，细时步 `0.0024389712 J` | [运行](../../runs/W51/P104/20261230T063219Z-offline.iQsSPG/stdout.log) |
| 课程测试 | 4 项通过，覆盖平衡点、重力方向、能量偏差和非法步长 | [测试](../../runs/W51/P104/20261230T063219Z-contract.wpRlYc/stderr.log) |
| Drake SDK | 1 秒状态差 `6.31e-5 rad`、`4.56e-8 rad/s`，角加速度梯度 `[-18.7437019, 0, 4]`，QP 解 `0.2 N·m` | [指标](../../runs/W51/P104/20261230T063233Z-official.qTxGZW/stdout.log) |
| 上游官方例子 | `v1.51.1` 原文件在 Agg 后端完成 0.1 秒模拟，退出 0，有非交互绘图提示 | [命令](../../runs/W51/P104/20261230T063233Z-official.gW73Hi/argv.sh) · [退出码](../../runs/W51/P104/20261230T063233Z-official.gW73Hi/exit-code.txt) · [提示](../../runs/W51/P104/20261230T063233Z-official.gW73Hi/stderr.log) |
| 上游测试 | 同一发行源码的 `pendulum_test.py` 收集 6 项，全部通过 | [测试](../../runs/W51/P104/20261230T063233Z-upstream-test.l5MXCJ/stderr.log) |

SDK 初次预跑读取的是摆杆状态对象的旧值，实测得到原初值 `[0.3, 0]`。随后改用 `Context.SetContinuousState` 写入并从仿真上下文读取，状态对照通过。
