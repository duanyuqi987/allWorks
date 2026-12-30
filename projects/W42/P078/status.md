# W42 P078 逐仓验收

提交 `5ef2e6f9e0c6c75802906b54dc4941282f53a3ef`。 [上游仓库](https://github.com/browserbase/stagehand)

案例环境为 CPU。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W42/P078/checkout.json) |
| 环境 | 通过 | [exit-code.txt](../../../runs/W42/P078/20261230T023820Z-env.wrwmF3/exit-code.txt) · [exit-code.txt](../../../runs/W42/P078/20261230T023901Z-build.KBW9QI/exit-code.txt) · [stdout.log](../../../runs/W42/P078/20261230T023901Z-build.KBW9QI/stdout.log) · [exit-code.txt](../../../runs/W42/P078/20261230T024631Z-env.cAITc9/exit-code.txt) · [stdout.log](../../../runs/W42/P078/20261230T024631Z-env.cAITc9/stdout.log) |
| 源码分析 | 通过 | [source.md](../../../projects/W42/P078/source.md) |
| 官方案例 | 通过 | [exit-code.txt](../../../runs/W42/P078/20261230T025030Z-official.p1QcgA/exit-code.txt) · [vitest.json](../../../runs/W42/P078/20261230T025030Z-official.p1QcgA/vitest.json) |
| 上游测试 | 通过 | [exit-code.txt](../../../runs/W42/P078/20261230T024355Z-upstream-test.saZ9ZG/exit-code.txt) · [vitest.json](../../../runs/W42/P078/20261230T024355Z-upstream-test.saZ9ZG/vitest.json) |
| 课程自动化 | 通过 | [exit-code.txt](../../../runs/W42/P078/20261230T025030Z-contract.9Jm2r6/exit-code.txt) · [result.json](../../../runs/W42/P078/20261230T025030Z-contract.9Jm2r6/result.json) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md) · [环境和输入锁](lock.json)

- P078 固定源码构建的 Stagehand 和完整 Chrome 在回环页完成 17 项官方本地浏览器用例、46 项上游单测及空输入／有效工位的自动对照。官方快测使用固定模型回调。
