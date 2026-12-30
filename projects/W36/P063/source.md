# W36 P063 Hugging Face speech-to-speech 源码分析

固定提交 `b36689b4ca0001ddd77228e2247d77a47800eed3`。复现选用官方 `serve` 和 README 的 llama.cpp 适配路径，在 CPU 串联 Silero、Faster Whisper、Qwen3.5 与 Kokoro。源码使用 Apache-2.0。[上游源码](https://github.com/huggingface/speech-to-speech/tree/b36689b4ca0001ddd77228e2247d77a47800eed3)

| 源码位置 | 输入输出与调用关系 |
| --- | --- |
| `src/speech_to_speech/s2s_pipeline.py:414,628,802` | CLI 选择后端，构造各自的模型设置和隔离队列，组合 VAD、STT、文本处理和 TTS。实时入口构造每个 pipeline 的 session 状态和输出通知。 [管线工厂](https://github.com/huggingface/speech-to-speech/blob/b36689b4ca0001ddd77228e2247d77a47800eed3/src/speech_to_speech/s2s_pipeline.py#L628) |
| `src/speech_to_speech/api/openai_realtime/websocket_router.py:739` 与 `.../handlers/audio.py` | 连接分配到一个管线实例。接入 `input_audio_buffer.append` 后解码 PCM、按会话采样率重采样，再交给 VAD。输出按协商采样率发送 `response.output_audio.delta`，文本和响应状态走同一 WebSocket。 [WebSocket 路由](https://github.com/huggingface/speech-to-speech/blob/b36689b4ca0001ddd77228e2247d77a47800eed3/src/speech_to_speech/api/openai_realtime/websocket_router.py#L739) |
| `src/speech_to_speech/VAD/vad_handler.py:184,654` 与 `src/speech_to_speech/STT/faster_whisper_handler.py:45,109` | Silero 概率驱动分段和开始、结束事件，已提交的语音帧送入 Whisper。CTranslate2 CPU 读取固定模型路径，INT8 解码后给出转写语言和文本。 [VAD 入口](https://github.com/huggingface/speech-to-speech/blob/b36689b4ca0001ddd77228e2247d77a47800eed3/src/speech_to_speech/VAD/vad_handler.py#L654) [Whisper 入口](https://github.com/huggingface/speech-to-speech/blob/b36689b4ca0001ddd77228e2247d77a47800eed3/src/speech_to_speech/STT/faster_whisper_handler.py#L109) |
| `src/speech_to_speech/LLM/responses_api_language_model.py:74,190` 与 `src/speech_to_speech/TTS/kokoro_handler.py:89,406` | 适配器把转写连同对话上下文发送给本机 `/v1/responses`。回复文本流经句子分块后，由 Kokoro 的 `KPipeline` 输出波形，在 TTS 管线边界转换成 PCM 流。 [LLM 入口](https://github.com/huggingface/speech-to-speech/blob/b36689b4ca0001ddd77228e2247d77a47800eed3/src/speech_to_speech/LLM/responses_api_language_model.py#L190) [Kokoro 入口](https://github.com/huggingface/speech-to-speech/blob/b36689b4ca0001ddd77228e2247d77a47800eed3/src/speech_to_speech/TTS/kokoro_handler.py#L406) |

`scripts/synthetic_conversation_realtime_client.py` 自带合成语音分片和尾静音逻辑。项目验证器传入已有的 Kokoro 英语 PCM，让上游函数以 20 ms 时基发送，无需系统麦克风。 [上游合成输入客户端](https://github.com/huggingface/speech-to-speech/blob/b36689b4ca0001ddd77228e2247d77a47800eed3/scripts/synthetic_conversation_realtime_client.py#L185)
