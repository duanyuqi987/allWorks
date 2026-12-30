# P084 Mem0 环境和复现

Ubuntu 22.04 上安装锁定源码、独立 Python 环境和本地 Qdrant 客户端。按公开 Memory API 的添加、检索流程，在本机回环提供固定十维嵌入的 HTTP 夹具。写入两名测试用户各自的记忆，目标用户得到其所属记录 1 条，未知用户得到 0 条。独立回归结果一致，上游记忆辅助函数测试 26 项通过。

最初的 `mock` provider 未注册，入口配置因此拒绝。当前复跑使用正式的 OpenAI 兼容配置连接本地确定性端点。该案例覆盖用户作用域与持久化向量写读。LLM 推断、自然语言的嵌入质量及长文本 NLP 均超出该用例。

```bash
bash projects/W41/P084/verify.sh official
bash projects/W41/P084/verify.sh upstream-test
bash projects/W41/P084/verify.sh contract
```

补跑通过 `Memory.update` 与 `Memory.delete`。关闭向量库后由全新解释器打开相同数据目录，被删除的用户为 0 条，另一用户仍为 1 条。

## 本次验收证据

| 阶段 | 命令 | 输出 | 退出码 |
| --- | --- | --- | --- |
| 环境 | [命令](../../../runs/W41/P084/20261230T021012Z-env.apMFBn/argv.sh) | [输出](../../../runs/W41/P084/20261230T021012Z-env.apMFBn/python.txt) | [退出码](../../../runs/W41/P084/20261230T021012Z-env.apMFBn/exit-code.txt) |
| 官方案例 | [命令](../../../runs/W41/P084/20261230T060152Z-official.HGXFeD/argv.sh) | [输出](../../../runs/W41/P084/20261230T060152Z-official.HGXFeD/metrics.json) | [退出码](../../../runs/W41/P084/20261230T060152Z-official.HGXFeD/exit-code.txt) |
| 上游测试 | [命令](../../../runs/W41/P084/20261230T021504Z-upstream-test.iIbh8D/argv.sh) | [输出](../../../runs/W41/P084/20261230T021504Z-upstream-test.iIbh8D/stdout.log) | [退出码](../../../runs/W41/P084/20261230T021504Z-upstream-test.iIbh8D/exit-code.txt) |
| 课程断言 | [命令](../../../runs/W41/P084/20261230T060221Z-contract.kO86pq/argv.sh) | [输出](../../../runs/W41/P084/20261230T060221Z-contract.kO86pq/metrics.json) | [退出码](../../../runs/W41/P084/20261230T060221Z-contract.kO86pq/exit-code.txt) |
