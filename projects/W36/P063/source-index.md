# P063 上游源码索引

课程周次 W36。真实提交为 b36689b4ca0001ddd77228e2247d77a47800eed3，Git 树有 480 条文件或子模块记录。

[固定提交](https://github.com/huggingface/speech-to-speech/tree/b36689b4ca0001ddd77228e2247d77a47800eed3) · [课程阅读要求](../../../inputs/EmbodiedAI_95_Labs_48Weeks/weeks/W36/P063_speech-to-speech/SOURCE_MAP.md)

以下入口来自该提交的文件树。调用链、可运行用例与测试结果见各项目验收记录。

## 课程提及路径

- [docs/configuration.md](https://github.com/huggingface/speech-to-speech/blob/b36689b4ca0001ddd77228e2247d77a47800eed3/docs/configuration.md)
- [docs/echo-cancellation.md](https://github.com/huggingface/speech-to-speech/blob/b36689b4ca0001ddd77228e2247d77a47800eed3/docs/echo-cancellation.md)
- [docs/nvidia-nim-tts.md](https://github.com/huggingface/speech-to-speech/blob/b36689b4ca0001ddd77228e2247d77a47800eed3/docs/nvidia-nim-tts.md)
- [docs/openai-compatible-stt.md](https://github.com/huggingface/speech-to-speech/blob/b36689b4ca0001ddd77228e2247d77a47800eed3/docs/openai-compatible-stt.md)
- [docs/openai-compatible-tts.md](https://github.com/huggingface/speech-to-speech/blob/b36689b4ca0001ddd77228e2247d77a47800eed3/docs/openai-compatible-tts.md)
- [docs/response-latency.md](https://github.com/huggingface/speech-to-speech/blob/b36689b4ca0001ddd77228e2247d77a47800eed3/docs/response-latency.md)
- [docs/vibe-checks.md](https://github.com/huggingface/speech-to-speech/blob/b36689b4ca0001ddd77228e2247d77a47800eed3/docs/vibe-checks.md)
- [example_configs/mac.yaml](https://github.com/huggingface/speech-to-speech/blob/b36689b4ca0001ddd77228e2247d77a47800eed3/example_configs/mac.yaml)
- [tests/__init__.py](https://github.com/huggingface/speech-to-speech/blob/b36689b4ca0001ddd77228e2247d77a47800eed3/tests/__init__.py)
- [tests/install_smoke.py](https://github.com/huggingface/speech-to-speech/blob/b36689b4ca0001ddd77228e2247d77a47800eed3/tests/install_smoke.py)
- [tests/llm_history.py](https://github.com/huggingface/speech-to-speech/blob/b36689b4ca0001ddd77228e2247d77a47800eed3/tests/llm_history.py)
- [tests/reopen_dispatch.py](https://github.com/huggingface/speech-to-speech/blob/b36689b4ca0001ddd77228e2247d77a47800eed3/tests/reopen_dispatch.py)

本类识别 384 条。

## 依赖与许可证

- [Dockerfile](https://github.com/huggingface/speech-to-speech/blob/b36689b4ca0001ddd77228e2247d77a47800eed3/Dockerfile)
- [LICENSE](https://github.com/huggingface/speech-to-speech/blob/b36689b4ca0001ddd77228e2247d77a47800eed3/LICENSE)
- [pyproject.toml](https://github.com/huggingface/speech-to-speech/blob/b36689b4ca0001ddd77228e2247d77a47800eed3/pyproject.toml)
- [README.md](https://github.com/huggingface/speech-to-speech/blob/b36689b4ca0001ddd77228e2247d77a47800eed3/README.md)

本类识别 4 条。

## 官方示例线索

- [demo/auth.py](https://github.com/huggingface/speech-to-speech/blob/b36689b4ca0001ddd77228e2247d77a47800eed3/demo/auth.py)
- [demo/limiter.py](https://github.com/huggingface/speech-to-speech/blob/b36689b4ca0001ddd77228e2247d77a47800eed3/demo/limiter.py)
- [demo/main.js](https://github.com/huggingface/speech-to-speech/blob/b36689b4ca0001ddd77228e2247d77a47800eed3/demo/main.js)
- [demo/s2s-realtime-client.js](https://github.com/huggingface/speech-to-speech/blob/b36689b4ca0001ddd77228e2247d77a47800eed3/demo/s2s-realtime-client.js)
- [demo/server.py](https://github.com/huggingface/speech-to-speech/blob/b36689b4ca0001ddd77228e2247d77a47800eed3/demo/server.py)
- [demo/turn-latency.js](https://github.com/huggingface/speech-to-speech/blob/b36689b4ca0001ddd77228e2247d77a47800eed3/demo/turn-latency.js)
- [examples/realtime_web_search_tool.py](https://github.com/huggingface/speech-to-speech/blob/b36689b4ca0001ddd77228e2247d77a47800eed3/examples/realtime_web_search_tool.py)
- [examples/realtime_youcom_search_tool.py](https://github.com/huggingface/speech-to-speech/blob/b36689b4ca0001ddd77228e2247d77a47800eed3/examples/realtime_youcom_search_tool.py)
- [demo/livekit/agent.py](https://github.com/huggingface/speech-to-speech/blob/b36689b4ca0001ddd77228e2247d77a47800eed3/demo/livekit/agent.py)
- [demo/ui/account.js](https://github.com/huggingface/speech-to-speech/blob/b36689b4ca0001ddd77228e2247d77a47800eed3/demo/ui/account.js)
- [demo/ui/chat.js](https://github.com/huggingface/speech-to-speech/blob/b36689b4ca0001ddd77228e2247d77a47800eed3/demo/ui/chat.js)
- [demo/ui/dom.js](https://github.com/huggingface/speech-to-speech/blob/b36689b4ca0001ddd77228e2247d77a47800eed3/demo/ui/dom.js)

本类识别 19 条。

## 测试与持续集成线索

- [tests/__init__.py](https://github.com/huggingface/speech-to-speech/blob/b36689b4ca0001ddd77228e2247d77a47800eed3/tests/__init__.py)
- [tests/install_smoke.py](https://github.com/huggingface/speech-to-speech/blob/b36689b4ca0001ddd77228e2247d77a47800eed3/tests/install_smoke.py)
- [tests/llm_history.py](https://github.com/huggingface/speech-to-speech/blob/b36689b4ca0001ddd77228e2247d77a47800eed3/tests/llm_history.py)
- [tests/reopen_dispatch.py](https://github.com/huggingface/speech-to-speech/blob/b36689b4ca0001ddd77228e2247d77a47800eed3/tests/reopen_dispatch.py)
- [tests/test_audio_input_notifier.py](https://github.com/huggingface/speech-to-speech/blob/b36689b4ca0001ddd77228e2247d77a47800eed3/tests/test_audio_input_notifier.py)
- [tests/test_auto_language_spelling.py](https://github.com/huggingface/speech-to-speech/blob/b36689b4ca0001ddd77228e2247d77a47800eed3/tests/test_auto_language_spelling.py)
- [tests/test_backend_registry.py](https://github.com/huggingface/speech-to-speech/blob/b36689b4ca0001ddd77228e2247d77a47800eed3/tests/test_backend_registry.py)
- [tests/test_base_handler_wakeup.py](https://github.com/huggingface/speech-to-speech/blob/b36689b4ca0001ddd77228e2247d77a47800eed3/tests/test_base_handler_wakeup.py)
- [tests/test_base_tts_handler.py](https://github.com/huggingface/speech-to-speech/blob/b36689b4ca0001ddd77228e2247d77a47800eed3/tests/test_base_tts_handler.py)
- [tests/test_benchmark_stt.py](https://github.com/huggingface/speech-to-speech/blob/b36689b4ca0001ddd77228e2247d77a47800eed3/tests/test_benchmark_stt.py)
- [tests/test_chat.py](https://github.com/huggingface/speech-to-speech/blob/b36689b4ca0001ddd77228e2247d77a47800eed3/tests/test_chat.py)
- [tests/test_chat_completions_backend.py](https://github.com/huggingface/speech-to-speech/blob/b36689b4ca0001ddd77228e2247d77a47800eed3/tests/test_chat_completions_backend.py)

本类识别 179 条。
