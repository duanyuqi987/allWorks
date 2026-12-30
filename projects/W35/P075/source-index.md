# P075 上游源码索引

课程周次 W35。真实提交为 d4f413da12265c0e65b8df4a88284594afc8841f，Git 树有 1891 条文件或子模块记录。

[固定提交](https://github.com/livekit/agents/tree/d4f413da12265c0e65b8df4a88284594afc8841f) · [课程阅读要求](../../../inputs/EmbodiedAI_95_Labs_48Weeks/weeks/W35/P075_agents/SOURCE_MAP.md)

以下入口来自该提交的文件树。调用链、可运行用例与测试结果见各项目验收记录。

## 课程提及路径

- [examples/.env.example](https://github.com/livekit/agents/blob/d4f413da12265c0e65b8df4a88284594afc8841f/examples/.env.example)
- [examples/.gitignore](https://github.com/livekit/agents/blob/d4f413da12265c0e65b8df4a88284594afc8841f/examples/.gitignore)
- [examples/Dockerfile-example](https://github.com/livekit/agents/blob/d4f413da12265c0e65b8df4a88284594afc8841f/examples/Dockerfile-example)
- [examples/Dockerfile-example.dockerignore](https://github.com/livekit/agents/blob/d4f413da12265c0e65b8df4a88284594afc8841f/examples/Dockerfile-example.dockerignore)
- [examples/playground.yaml](https://github.com/livekit/agents/blob/d4f413da12265c0e65b8df4a88284594afc8841f/examples/playground.yaml)
- [examples/README.md](https://github.com/livekit/agents/blob/d4f413da12265c0e65b8df4a88284594afc8841f/examples/README.md)
- [examples/avatar/actions.py](https://github.com/livekit/agents/blob/d4f413da12265c0e65b8df4a88284594afc8841f/examples/avatar/actions.py)
- [examples/avatar/agent.py](https://github.com/livekit/agents/blob/d4f413da12265c0e65b8df4a88284594afc8841f/examples/avatar/agent.py)
- [examples/avatar/Dockerfile](https://github.com/livekit/agents/blob/d4f413da12265c0e65b8df4a88284594afc8841f/examples/avatar/Dockerfile)
- [examples/avatar/hold_music.py](https://github.com/livekit/agents/blob/d4f413da12265c0e65b8df4a88284594afc8841f/examples/avatar/hold_music.py)
- [examples/avatar/inference_agent.py](https://github.com/livekit/agents/blob/d4f413da12265c0e65b8df4a88284594afc8841f/examples/avatar/inference_agent.py)
- [examples/avatar/personas.py](https://github.com/livekit/agents/blob/d4f413da12265c0e65b8df4a88284594afc8841f/examples/avatar/personas.py)

本类识别 1509 条。

## 依赖与许可证

- [LICENSE](https://github.com/livekit/agents/blob/d4f413da12265c0e65b8df4a88284594afc8841f/LICENSE)
- [pyproject.toml](https://github.com/livekit/agents/blob/d4f413da12265c0e65b8df4a88284594afc8841f/pyproject.toml)
- [README.md](https://github.com/livekit/agents/blob/d4f413da12265c0e65b8df4a88284594afc8841f/README.md)

本类识别 3 条。

## 官方示例线索

- [examples/avatar/actions.py](https://github.com/livekit/agents/blob/d4f413da12265c0e65b8df4a88284594afc8841f/examples/avatar/actions.py)
- [examples/avatar/agent.py](https://github.com/livekit/agents/blob/d4f413da12265c0e65b8df4a88284594afc8841f/examples/avatar/agent.py)
- [examples/avatar/hold_music.py](https://github.com/livekit/agents/blob/d4f413da12265c0e65b8df4a88284594afc8841f/examples/avatar/hold_music.py)
- [examples/avatar/inference_agent.py](https://github.com/livekit/agents/blob/d4f413da12265c0e65b8df4a88284594afc8841f/examples/avatar/inference_agent.py)
- [examples/avatar/personas.py](https://github.com/livekit/agents/blob/d4f413da12265c0e65b8df4a88284594afc8841f/examples/avatar/personas.py)
- [examples/data_capture_sim/agent.py](https://github.com/livekit/agents/blob/d4f413da12265c0e65b8df4a88284594afc8841f/examples/data_capture_sim/agent.py)
- [examples/drive_thru/agent.py](https://github.com/livekit/agents/blob/d4f413da12265c0e65b8df4a88284594afc8841f/examples/drive_thru/agent.py)
- [examples/drive_thru/database.py](https://github.com/livekit/agents/blob/d4f413da12265c0e65b8df4a88284594afc8841f/examples/drive_thru/database.py)
- [examples/drive_thru/order.py](https://github.com/livekit/agents/blob/d4f413da12265c0e65b8df4a88284594afc8841f/examples/drive_thru/order.py)
- [examples/drive_thru/simulation.py](https://github.com/livekit/agents/blob/d4f413da12265c0e65b8df4a88284594afc8841f/examples/drive_thru/simulation.py)
- [examples/expressive_agent/agent.py](https://github.com/livekit/agents/blob/d4f413da12265c0e65b8df4a88284594afc8841f/examples/expressive_agent/agent.py)
- [examples/expressive_agent/duplex_agent.py](https://github.com/livekit/agents/blob/d4f413da12265c0e65b8df4a88284594afc8841f/examples/expressive_agent/duplex_agent.py)

本类识别 121 条。

## 测试与持续集成线索

- [tests/__init__.py](https://github.com/livekit/agents/blob/d4f413da12265c0e65b8df4a88284594afc8841f/tests/__init__.py)
- [tests/concurrency.py](https://github.com/livekit/agents/blob/d4f413da12265c0e65b8df4a88284594afc8841f/tests/concurrency.py)
- [tests/conftest.py](https://github.com/livekit/agents/blob/d4f413da12265c0e65b8df4a88284594afc8841f/tests/conftest.py)
- [tests/fake_io.py](https://github.com/livekit/agents/blob/d4f413da12265c0e65b8df4a88284594afc8841f/tests/fake_io.py)
- [tests/fake_llm.py](https://github.com/livekit/agents/blob/d4f413da12265c0e65b8df4a88284594afc8841f/tests/fake_llm.py)
- [tests/fake_realtime.py](https://github.com/livekit/agents/blob/d4f413da12265c0e65b8df4a88284594afc8841f/tests/fake_realtime.py)
- [tests/fake_session.py](https://github.com/livekit/agents/blob/d4f413da12265c0e65b8df4a88284594afc8841f/tests/fake_session.py)
- [tests/fake_stt.py](https://github.com/livekit/agents/blob/d4f413da12265c0e65b8df4a88284594afc8841f/tests/fake_stt.py)
- [tests/fake_stt_sdk.py](https://github.com/livekit/agents/blob/d4f413da12265c0e65b8df4a88284594afc8841f/tests/fake_stt_sdk.py)
- [tests/fake_stt_transport.py](https://github.com/livekit/agents/blob/d4f413da12265c0e65b8df4a88284594afc8841f/tests/fake_stt_transport.py)
- [tests/fake_tts.py](https://github.com/livekit/agents/blob/d4f413da12265c0e65b8df4a88284594afc8841f/tests/fake_tts.py)
- [tests/fake_turn_detector_ws.py](https://github.com/livekit/agents/blob/d4f413da12265c0e65b8df4a88284594afc8841f/tests/fake_turn_detector_ws.py)

本类识别 401 条。
