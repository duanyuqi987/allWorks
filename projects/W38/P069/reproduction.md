# P069 CrewAI 环境和复现

Ubuntu 22.04、Python 3.12，隔离部署固定源码。LanceDB 官方轮包在默认安装流中超时，改用公开发布 SHA-256 分片续传获取同一轮包，完成完整依赖检查和冻结。

复现官方 Flow 装饰器与 SQLite 状态保存流程。课程库存场景按顺序执行两个步骤，初次计数为 3。使用同一状态 ID 恢复后计数为 6，新状态 ID 仍从 3 开始。原版持久化子套件 27 项通过、4 项由上游跳过。仓库级录制夹具依赖是本组用例的可选环境，测试命令只保留本组需要的 pytest 夹具。

```bash
bash projects/W38/P069/verify.sh official
bash projects/W38/P069/verify.sh upstream-test
bash projects/W38/P069/verify.sh contract
```

## 本次验收证据

| 阶段 | 命令 | 输出 | 退出码 |
| --- | --- | --- | --- |
| 环境 | [命令](../../../runs/W38/P069/20261230T024337Z-env.kD9Rxc/argv.sh) | [输出](../../../runs/W38/P069/20261230T024337Z-env.kD9Rxc/python.txt) | [退出码](../../../runs/W38/P069/20261230T024337Z-env.kD9Rxc/exit-code.txt) |
| 官方案例 | [命令](../../../runs/W38/P069/20261230T024637Z-official.O6VPfn/argv.sh) | [输出](../../../runs/W38/P069/20261230T024637Z-official.O6VPfn/metrics.json) | [退出码](../../../runs/W38/P069/20261230T024637Z-official.O6VPfn/exit-code.txt) |
| 上游测试 | [命令](../../../runs/W38/P069/20261230T024817Z-upstream-test.8CKocK/argv.sh) | [输出](../../../runs/W38/P069/20261230T024817Z-upstream-test.8CKocK/stdout.log) | [退出码](../../../runs/W38/P069/20261230T024817Z-upstream-test.8CKocK/exit-code.txt) |
| 课程断言 | [命令](../../../runs/W38/P069/20261230T024645Z-contract.ufb8AA/argv.sh) | [输出](../../../runs/W38/P069/20261230T024645Z-contract.ufb8AA/metrics.json) | [退出码](../../../runs/W38/P069/20261230T024645Z-contract.ufb8AA/exit-code.txt) |
