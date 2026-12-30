# P089 Promptfoo 源码导读

锁定原始 Git 提交 `15b41af8dd509410adedaa17012ab16168fdcf3a`，工作树包版本为 `0.128.0`。使用同一工作树的锁文件与本地 CLI 构建入口。

| 文件 | 调用链 |
| --- | --- |
| [评估命令](../../../upstream/W44/P089/src/commands/eval.ts) | 加载提示与断言配置，执行评估并写出 JSON 结果。 |
| [断言处理](../../../upstream/W44/P089/src/assertions) | 用确定性文本规则评估实际响应，测试无需使用生成模型。 |
| [官方 Echo 烟测配置](../../../upstream/W44/P089/test/smoke/fixtures/configs/contains-assertion.yaml) | 对原样返回的句子执行两个 `contains` 检查。 |
| [原始 contains 测试](../../../upstream/W44/P089/test/assertions/contains.test.ts) | 覆盖包含、反向条件、参数与测试结果。 |
