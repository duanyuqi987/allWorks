# P115 Crocoddyl CPU 实验

v3.2.1 的原版 LQR 基准实际构造 100 个 shooting 节点，以一个 FDDP 迭代完成 5 次试跑，求解平均 2.070 ms。该值仅对应本次短基准。上游原版饱和函数测试按脚本自己的 `unittest` 入口运行，2 项通过。用 pytest 不加筛选时会额外收集没有绑定模型的抽象父类，此时该父类的两项 setup 失败。 [基准](../../runs/W54/P115/20261230T072659Z-official.Zt4pFx/stdout.log) · [原版测试](../../runs/W54/P115/20261230T073249Z-upstream-test.pADvnK/stdout.log)

课程用两状态一输入的离散模型验证 `Ax+Bu`，执行 60 个节点的无头优化并独立复跑。终点范数、代价和重复误差见真实输出。 [单步检查](../../runs/W54/P115/20261230T073003Z-offline.cRb7lm/stdout.log) · [收敛与复跑](../../runs/W54/P115/20261230T073003Z-contract.d8k0bo/metrics.json)
