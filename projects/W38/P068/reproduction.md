# P068 DSPy 本地结构化预测

使用上游文档给出的 OpenAI 兼容本地端点和公开的 Predict 接口。P056 的 llama-server 仅在隔离网络命名空间的回环上提供 Qwen3.5 0.8B Q4_0 CPU 推理。测试退出时清理该模型进程。用两个独立运行目录执行 red、blue 分类和 green 枚举边界。

~~~bash
cd /media/ps/lanyuebot/ThirdWorks/allWorks
bash projects/W38/P068/verify.sh
bash projects/W38/P068/verify.sh contract
~~~

分类结果分别为 red 和 blue，非法枚举值触发 AdapterParseError。上游 52 项签名测试通过，出现 2 条关于弃用字段的提示。本实验覆盖本地模型接入和类型约束，提示优化及指标统计待扩展。

[官方本地调用说明](https://github.com/stanfordnlp/dspy/blob/c4e2fbddae79fc6aa7a13b61095af98494dbb090/docs/docs/learn/programming/language_models.md#L68) · [官方案例结果](../../../runs/W38/P068/20261229T103803Z-official.IKYjX7/metrics.json) · [独立复测输出](../../../runs/W38/P068/20261229T103806Z-contract.3KOARG/metrics.json) · [52 项上游测试](../../../runs/W38/P068/20261229T103747Z-upstream-test.7PlZzx/stdout.log)
