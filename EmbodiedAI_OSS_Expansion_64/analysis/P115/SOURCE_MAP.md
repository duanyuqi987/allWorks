# P115 Crocoddyl 源码入口

固定 devel 提交 `1f691f05361e3778a51bf0a2237ce011299a5e01` 中，LQR 样例从状态矩阵、输入矩阵和二次代价构建离散动作模型，再把一组动作模型合为 `ShootingProblem`，传给 FDDP。devel 使用新的 `DynamicsSolverType` 接口。CPU 验收采用同一上游的 v3.2.1、固定提交 `174c6082f0aef4dca80fa767f47fe025d6c4fef1` 与 PyPI `3.2.1.1`。原 devel 的示例导入到了新枚举，在现有发行绑定中未通过。 [当前示例](https://github.com/loco-3d/crocoddyl/blob/1f691f05361e3778a51bf0a2237ce011299a5e01/examples/control/lqr_fwddyn.py) · [发行版基准](https://github.com/loco-3d/crocoddyl/blob/174c6082f0aef4dca80fa767f47fe025d6c4fef1/benchmark/lqr_optctrl.py)

环境使用 Python 3.12，复用 P114 已校验的 Pinocchio 4.1.0 和 Boost 1.90.0 轮包，在 P115 私有环境新装 `crocoddyl` 和 `libcrocoddyl`。选定 LQR 案例不需要真实机器人数据或图形界面。 [环境证据](../../runs/W54/P115/20261230T072048Z-env.uaah61/stdout.log)
