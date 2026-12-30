# W14 P017 逐仓验收

提交 `5c2ec81cb17532d32f7922dd7fcaae40d123b71a`。 [上游仓库](https://github.com/isaac-sim/IsaacLab)

案例环境为 CUDA。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W14/P017/checkout.json) · [exit-code.txt](../../../runs/W14/P017/20261230T064905Z-fetch.bsijSf/exit-code.txt) |
| 环境 | 通过 | [stdout.log](../../../runs/W14/P017/20261230T065840Z-build.LPypb5/stdout.log) · [stdout.log](../../../runs/W14/P017/20261230T065841Z-env.H0nQBn/stdout.log) · [cartpole-assets.sha256](../../../projects/W14/P017/cartpole-assets.sha256) · [exit-code.txt](../../../runs/W14/P017/20261230T065840Z-build.LPypb5/exit-code.txt) · [exit-code.txt](../../../runs/W14/P017/20261230T065841Z-env.H0nQBn/exit-code.txt) |
| 源码分析 | 通过 | [source.md](../../../projects/W14/P017/source.md) · [source-index.md](../../../projects/W14/P017/source-index.md) |
| 官方案例 | 通过 | [metrics.json](../../../runs/W14/P017/20261230T065842Z-official.Vbdryc/metrics.json) · [stdout.log](../../../runs/W14/P017/20261230T065842Z-official.Vbdryc/stdout.log) · [reproduction.md](../../../projects/W14/P017/reproduction.md) · [exit-code.txt](../../../runs/W14/P017/20261230T065842Z-official.Vbdryc/exit-code.txt) |
| 上游测试 | 通过 | [stdout.log](../../../runs/W14/P017/20261230T065900Z-upstream-test.6DE8vu/stdout.log) · [junit.xml](../../../runs/W14/P017/20261230T065900Z-upstream-test.6DE8vu/junit.xml) · [exit-code.txt](../../../runs/W14/P017/20261230T065900Z-upstream-test.6DE8vu/exit-code.txt) |
| 课程自动化 | 通过 | [metrics.json](../../../runs/W14/P017/20261230T065848Z-contract.SuohpC/metrics.json) · [first.json](../../../runs/W14/P017/20261230T065848Z-contract.SuohpC/first.json) · [second.json](../../../runs/W14/P017/20261230T065848Z-contract.SuohpC/second.json) · [verify.sh](../../../projects/W14/P017/verify.sh) · [exit-code.txt](../../../runs/W14/P017/20261230T065848Z-contract.SuohpC/exit-code.txt) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md)

- P017 Isaac Lab v2.3.1 + Isaac Sim 4.5 在 RTX 5080 完成官方 Cartpole 两环境、32 步、一轮 PPO。回放校验 PhysX GPU 动力学实际启用，两次同种子各完成 20 步并触发 6 次重置，逐步指标最大绝对差为 0。上游原始仿真上下文测试 6 项通过。默认分支 3.1.0（9ac1da9）已锁定并完成源码导读，Isaac Sim 6.3 和 Newton 后端尚待该版本运行时。
