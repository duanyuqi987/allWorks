"""通过 LiveKit 官方 AgentSession 接口检查本地文本会话。"""

import asyncio
import json
import os
from pathlib import Path

from livekit.agents import Agent, AgentSession
from livekit.plugins import openai


async def main():
    """固定两轮输入，通过官方适配器调用本机模型。"""
    model = openai.LLM(model="workcell", base_url=os.environ["EW_LOCAL_API"],
                       api_key="local-only", temperature=0, max_completion_tokens=40)
    answers = []
    async with model, AgentSession(llm=model) as session:
        await session.start(Agent(instructions="Reply only with the requested color, without punctuation."))
        for color in ("red", "blue"):
            result = await session.run(user_input=f"Reply with the single word {color}.")
            result.expect.next_event().is_message(role="assistant")
            printed = [item.text_content for item in session.history.items
                       if getattr(item, "role", None) == "assistant"]
            assert printed[-1].strip().lower().strip(".") == color, printed
            answers.append(printed[-1])
    output = json.dumps({"assistant_replies": answers, "turns": len(answers)})
    print(output)
    (Path(os.environ["EW_RUN_DIR"]) / "metrics.json").write_text(output + "\n")


if __name__ == "__main__":
    asyncio.run(main())
