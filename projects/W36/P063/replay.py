"""用官方测试客户端的 PCM 流程验证纯本地语音往返。"""

import asyncio
import base64
import json
import os
import re
import runpy
import sys
import time
from pathlib import Path

import numpy as np
from scipy.signal import resample_poly
from websockets.asyncio.client import connect


ROOT = Path(os.environ["EW_ROOT"])
RUN = Path(os.environ["EW_RUN_DIR"])
AUDIO = ROOT / "runs/W33/P059/20261230T014956Z-official.7YTUJg/speech.wav"
ARITHMETIC = ROOT / "assets/P063/arithmetic-question.wav"
CLIENT = ROOT / "upstream/W36/P063/scripts/synthetic_conversation_realtime_client.py"


async def receive(socket):
    """取得下一个服务器 JSON 事件并限定等待时间。"""
    return json.loads(await asyncio.wait_for(socket.recv(), timeout=45.0))


async def reject_missing_item(socket):
    """请求普通不存在的会话条目，确认服务走标准错误协议。"""
    await socket.send(json.dumps({"type": "conversation.item.retrieve", "item_id": "course-missing-item"}))
    event = await receive(socket)
    assert event["type"] == "error" and "not_found" in json.dumps(event), event


async def setup_audio_session(socket):
    """设置 Realtime 协议的 24 kHz PCM、英语转写和 af_heart。"""
    initial = await receive(socket)
    assert initial["type"] == "session.created", initial
    audio_format = {"type": "audio/pcm", "rate": 24000}
    input_audio = {"format": audio_format, "transcription": {"model": "whisper-1", "language": "en"},
                   "turn_detection": {"type": "server_vad", "threshold": 0.50,
                                      "silence_duration_ms": 280, "create_response": True}}
    output_audio = {"format": audio_format, "voice": "af_heart"}
    session = {"type": "realtime", "audio": {"input": input_audio, "output": output_audio}, "tools": []}
    await socket.send(json.dumps({"type": "session.update", "session": session}))
    result = await receive(socket)
    assert result["type"] == "session.updated", result
    return result["session"]["audio"]["output"]["format"]["rate"]


async def run_turn(socket, pcm, upstream):
    """上传官方流式 PCM 块，收集识别文本、VAD 与真实波形数据。"""
    started = time.monotonic()
    sender = asyncio.create_task(upstream["stream_prompt"](socket, pcm))
    events, samples = [], bytearray()
    recognized, answer = "", ""
    while True:
        event = await receive(socket)
        kind = event["type"]
        events.append(kind)
        if kind == "conversation.item.input_audio_transcription.completed":
            recognized = event["transcript"]
        elif kind in ("response.output_audio.delta", "response.audio.delta"):
            samples.extend(base64.b64decode(event["delta"], validate=True))
        elif kind.endswith("audio_transcript.done"):
            answer = event["transcript"]
        elif kind == "response.done":
            assert event["response"]["status"] == "completed", event
            break
        elif kind == "error":
            raise RuntimeError(str(event))
    await sender
    return events, recognized, answer, samples, time.monotonic() - started


async def main(contract):
    """保存文本与回传 WAV 并断言 VAD、STT 和 TTS 端到端连通。"""
    upstream = runpy.run_path(str(CLIENT))
    source_pcm = upstream["load_pcm16_mono_16k"](ARITHMETIC if contract else AUDIO)
    source = np.frombuffer(source_pcm, dtype="<i2").astype(np.float32)
    pcm = np.clip(resample_poly(source, 3, 2), -32768.0, 32767.0).astype("<i2").tobytes()
    upstream["stream_prompt"].__globals__["CHUNK_BYTES"] = 960
    async with connect("ws://127.0.0.1:8765/v1/realtime", open_timeout=5) as socket:
        rate = await setup_audio_session(socket)
        if contract:
            await reject_missing_item(socket)
        events, text, answer, samples, elapsed = await run_turn(socket, pcm, upstream)
    assert "input_audio_buffer.speech_started" in events and "input_audio_buffer.speech_stopped" in events, events
    if contract:
        assert "plus" in text.lower() and re.search(r"\b(five|5)\b", answer.lower()), (text, answer)
        assert samples != pcm, "the generated response wave repeats the input exactly"
    else:
        assert "work" in text.lower() and "ready" in text.lower(), text
    assert answer.strip(), events
    output = np.frombuffer(samples, dtype="<i2")
    assert len(output) > rate // 4 and np.std(output) > 0, (len(output), rate)
    upstream["write_wav"](RUN / "reply.wav", samples, rate)
    data = {"input_transcript": text, "answer_transcript": answer, "reply_rate_hz": rate,
            "reply_samples": len(output), "reply_duration_s": len(output) / rate,
            "input_duration_s": len(pcm) / 48000, "elapsed_s": elapsed,
            "events": events, "unknown_item_rejected": contract}
    (RUN / "metrics.json").write_text(json.dumps(data, indent=2) + "\n")
    print(json.dumps({k: v for k, v in data.items() if k != "events"}))


if __name__ == "__main__":
    asyncio.run(main("--contract" in sys.argv))
