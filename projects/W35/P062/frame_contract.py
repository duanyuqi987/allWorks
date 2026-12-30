"""在 Pipecat 内存管线验证数据帧筛选和正常结束。"""

import asyncio
import json
import os
from pathlib import Path

from pipecat.frames.frames import EndFrame, LLMMessagesAppendFrame, TextFrame
from pipecat.processors.filters.frame_filter import FrameFilter
from pipecat.tests.utils import run_test


async def main():
    """只把两条文本帧传给下游，并保持结束帧可达。"""
    frames, _ = await run_test(
        FrameFilter((TextFrame,)), frames_to_send=[
            TextFrame("first"), LLMMessagesAppendFrame([]), TextFrame("second"), EndFrame(),
        ],
        send_end_frame=False,
    )
    labels = [type(frame).__name__ for frame in frames]
    messages = [frame.text for frame in frames if isinstance(frame, TextFrame)]
    assert labels == ["TextFrame", "TextFrame", "EndFrame"], labels
    assert messages == ["first", "second"], messages
    result = json.dumps({"forwarded": messages, "end_frame": isinstance(frames[-1], EndFrame)})
    print(result)
    (Path(os.environ["EW_RUN_DIR"]) / "metrics.json").write_text(result + "\n")


if __name__ == "__main__":
    asyncio.run(main())
