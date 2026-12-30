# P100 Newton 双摆源码分析

固定提交 `59871638a8bf8c8a13b8cd3fe25c4a8b1d5809ca`。官方案例用 `ModelBuilder` 添加两根刚体、两个转动关节和地面。每帧分 10 个子步，执行碰撞查询和 `SolverXPBD.step`，再交换读写状态。双缓冲使得逐帧保存数组时需要显式复制。 [公开双摆案例](https://github.com/newton-physics/newton/blob/59871638a8bf8c8a13b8cd3fe25c4a8b1d5809ca/newton/examples/basic/example_basic_pendulum.py)

环境使用原课程 P018 上已验证的 Python 和 Warp 1.20.0。补齐同一 Git 提交的 `newton/` 源码后从本地导入，运行器仅使用 CPU 后端。 [环境证据](../../runs/W50/P100/20261230T070237Z-env.jm7gP0/stdout.log)
