# P065 源码学习记录

上游提交 dd0cc4e44a210ef5e286f5f2c62f54ac909bc502。

- Runner 执行多轮模型、工具与终止条件，工具调用回执进入下一轮模型输入。 [src/agents/run.py:357](https://github.com/openai/openai-agents-python/blob/dd0cc4e44a210ef5e286f5f2c62f54ac909bc502/src/agents/run.py#L357)

- 官方测试替身对每轮返回预设响应，能检查是否消费全部脚本。 [src/agents/testing/model.py:262](https://github.com/openai/openai-agents-python/blob/dd0cc4e44a210ef5e286f5f2c62f54ac909bc502/src/agents/testing/model.py#L262)

- 上游例核验真实 Runner 何时调用工具并终止输出。 [tests/test_scripted_model.py:86](https://github.com/openai/openai-agents-python/blob/dd0cc4e44a210ef5e286f5f2c62f54ac909bc502/tests/test_scripted_model.py#L86)
