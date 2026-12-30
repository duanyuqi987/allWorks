# W13 P019 逐仓验收

提交 `0b8773ab17a2472e819ac366cd9f73d4df352435`。 [上游仓库](https://github.com/google-deepmind/mujoco_menagerie)

案例环境为 仿真。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W13/P019/checkout.json) |
| 环境 | 通过 | [pip-freeze.txt](../../../runs/W13/P019/20261229T095915Z-env.ixuKn7/pip-freeze.txt) · [exit-code.txt](../../../runs/W13/P019/20261229T095915Z-env.ixuKn7/exit-code.txt) |
| 源码分析 | 通过 | [source.md](../../../projects/W13/P019/source.md) |
| 官方案例 | 通过 | [stdout.log](../../../runs/W13/P019/20261229T100142Z-official.JPrG4b/stdout.log) · [inputs.sha256](../../../runs/W13/P019/20261229T100142Z-official.JPrG4b/inputs.sha256) · [exit-code.txt](../../../runs/W13/P019/20261229T100142Z-official.JPrG4b/exit-code.txt) |
| 上游测试 | 通过 | [stdout.log](../../../runs/W13/P019/20261229T100143Z-upstream-test.BqAkOJ/stdout.log) · [exit-code.txt](../../../runs/W13/P019/20261229T100143Z-upstream-test.BqAkOJ/exit-code.txt) |
| 课程自动化 | 通过 | [stderr.log](../../../runs/W13/P019/20261229T100152Z-contract.HSqmXS/stderr.log) · [exit-code.txt](../../../runs/W13/P019/20261229T100152Z-contract.HSqmXS/exit-code.txt) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md) · [环境和输入锁](lock.json)

- P019 官方 G1 场景双跑，29 轴、35 个网格，100 步推进 0.2 秒；上游 12 项和课程 2 项通过。
