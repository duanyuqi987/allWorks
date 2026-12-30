# W19 P029 逐仓验收

提交 `8088f6cfb42a8f307dc614735197796a86ce8490`。 [上游仓库](https://github.com/NVlabs/HOVER)

案例环境为 仿真。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W19/P029/checkout.json) |
| 环境 | 通过 | [pip-freeze.txt](../../../runs/W19/P029/20261230T022810Z-env.h0fyT9/pip-freeze.txt) · [exit-code.txt](../../../runs/W19/P029/20261230T022810Z-env.h0fyT9/exit-code.txt) |
| 源码分析 | 通过 | [source.md](../../../projects/W19/P029/source.md) |
| 官方案例 | 通过 | [metrics.json](../../../runs/W19/P029/20261230T022820Z-official.vafZq7/metrics.json) · [exit-code.txt](../../../runs/W19/P029/20261230T022820Z-official.vafZq7/exit-code.txt) |
| 上游测试 | 通过 | [stderr.log](../../../runs/W19/P029/20261230T022827Z-upstream-test.cLcfV1/stderr.log) · [exit-code.txt](../../../runs/W19/P029/20261230T022827Z-upstream-test.cLcfV1/exit-code.txt) |
| 课程自动化 | 通过 | [stderr.log](../../../runs/W19/P029/20261230T022834Z-contract.45Qv3U/stderr.log) · [exit-code.txt](../../../runs/W19/P029/20261230T022834Z-contract.45Qv3U/exit-code.txt) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md) · [环境和输入锁](lock.json)

- P029 H1 原始 PD MuJoCo 示例使用静止参考夹具，20 控制周期与 80 物理步通过。上游 19 项及课程 2 项通过。默认参考缺失，教师与学生策略待另验。
