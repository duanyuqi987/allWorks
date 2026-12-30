# P092 Temporal 源码导读

服务器固定到 1.33.0，提交 `27a8c6b8ba594e23f2664f08d59dc4c5255c8c5b`。官方 CLI 1.11.0 内嵌同版服务器，使用真实服务跑课程 worker。

| 文件 | 调用链 |
| --- | --- |
| [活动任务处理](../../../upstream/W45/P092-1.33.0/service/history/api/respondactivitytaskfailed/api.go) | 工作节点报告失败后，历史服务取得工作流执行上下文，按活动状态和错误类型决定后续事件。 |
| [重试间隔](../../../upstream/W45/P092-1.33.0/common/backoff/retrypolicy.go) | 重试策略从次数、最长等待、截止时间等约束计算下一次延迟。 |
| [重试执行](../../../upstream/W45/P092-1.33.0/common/backoff/retry.go) | 局部调用可在上下文取消或遇到终止条件时结束重试。 |
| [活动历史](../../../upstream/W45/P092-1.33.0/service/history/workflow/mutable_state_impl.go) | 工作流执行状态承载活动尝试次数及终止状态，客户端可由执行历史复查。 |
