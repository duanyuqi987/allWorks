# P075 LiveKit Agents 源码学习记录

固定提交 `d4f413da12265c0e65b8df4a88284594afc8841f`，从同仓安装 SDK 与 OpenAI 兼容适配器。

1. AgentSession.start 建立并启动当前 Agent。AgentSession.run 将一轮输入提交给会话并返回等待后续会话事件的 RunResult。[运行入口](https://github.com/livekit/agents/blob/d4f413da12265c0e65b8df4a88284594afc8841f/livekit-agents/livekit/agents/voice/agent_session.py#L907)
2. OpenAI 适配器接受显式 base_url，并把生成请求交给 AsyncClient。课程把它指向 P056 的本地回环地址。[适配器配置](https://github.com/livekit/agents/blob/d4f413da12265c0e65b8df4a88284594afc8841f/livekit-plugins/livekit-plugins-openai/livekit/plugins/openai/llm.py#L103)
3. RunResult 提供事件顺序断言。课程两轮检查角色及回复，会话单测选择了实时转录标识保留和未结束转录的打断条件。[结果断言](https://github.com/livekit/agents/blob/d4f413da12265c0e65b8df4a88284594afc8841f/livekit-agents/livekit/agents/voice/run_result.py#L153) · [上游测试](https://github.com/livekit/agents/blob/d4f413da12265c0e65b8df4a88284594afc8841f/tests/test_agent_session.py#L119)
