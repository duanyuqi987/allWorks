# P089 Promptfoo 环境和复现

Ubuntu 22.04、Node.js 24.15.0、npm 11.12.1。默认分支快照安装仓库锁文件并使用本地 TypeScript CLI。安装首次因连接中断退出，使用同一锁文件、缓存复用和 npm 重试参数后通过。

直接运行仓库内置 Echo provider 的 contains smoke 配置，两个文字断言通过。另用自有短句完成一条通过和一条失败，CLI 按预期退出 100，结果 JSON 与课程断言一致。原始 contains 与 CSV 用例通过。所有运行在隔离网络进行，本案例只校验文本评估和结果输出。

```bash
bash projects/W44/P089/verify.sh official
bash projects/W44/P089/verify.sh upstream-test
bash projects/W44/P089/verify.sh contract
```

## 本次验收证据

| 阶段 | 命令 | 输出 | 退出码 |
| --- | --- | --- | --- |
| 环境 | [命令](../../../runs/W44/P089/20261230T025159Z-env.KjbfZ4/argv.sh) | [输出](../../../runs/W44/P089/20261230T025159Z-env.KjbfZ4/stdout.log) | [退出码](../../../runs/W44/P089/20261230T025159Z-env.KjbfZ4/exit-code.txt) |
| 官方案例 | [命令](../../../runs/W44/P089/20261230T025703Z-official.jn08Zh/argv.sh) | [输出](../../../runs/W44/P089/20261230T025703Z-official.jn08Zh/metrics.json) | [退出码](../../../runs/W44/P089/20261230T025703Z-official.jn08Zh/exit-code.txt) |
| 上游测试 | [命令](../../../runs/W44/P089/20261230T025713Z-upstream-test.Faizcz/argv.sh) | [输出](../../../runs/W44/P089/20261230T025713Z-upstream-test.Faizcz/stdout.log) | [退出码](../../../runs/W44/P089/20261230T025713Z-upstream-test.Faizcz/exit-code.txt) |
| 课程断言 | [命令](../../../runs/W44/P089/20261230T025707Z-contract.9EqPuM/argv.sh) | [输出](../../../runs/W44/P089/20261230T025707Z-contract.9EqPuM/metrics.json) | [退出码](../../../runs/W44/P089/20261230T025707Z-contract.9EqPuM/exit-code.txt) |
