import asyncio
import json
import os
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread

from browser_use import Agent, Browser
from pydantic_ai.messages import ModelResponse, ToolCallPart
from pydantic_ai.models.function import FunctionModel


# 用固定的两轮工具消息重放本地浏览器案例，返回真实页面的 DOM 文本。
def scripted_fixture(url):
    code = (
        f"new_tab({url!r}); wait_for_load(); "
        "before = js(\"document.getElementById('state').textContent\"); "
        "js(\"document.getElementById('confirm').click()\"); "
        "after = js(\"document.getElementById('state').textContent\")"
    )
    responses = iter([
        ToolCallPart("python", {"code": code}),
        ToolCallPart("finish_from_repl", {"success": True, "expression": "f'{before}|{after}'"}),
    ])
    return FunctionModel(lambda _messages, _info: ModelResponse(parts=[next(responses)]))


# 新建一次性 Chromium 并读取 Agent 返回值，最后清理浏览器和配置。
async def run_case(url, workspace):
    browser = Browser("chromium", headless=True, executable_path=os.environ["CHROME"])
    agent = Agent("读取静态页面，点击确认并返回状态", scripted_fixture(url), browser=browser,
                  workspace=workspace, judge=False, use_vision=False, highlight_actions=False)
    try:
        result = await agent.run(max_steps=4, timeout=45)
        assert result.status == "completed", result.error
        return result.final_result()
    finally:
        await browser.stop()


# 对照只改事件处理器，检测返回值是否确实随页面行为变化。
async def main():
    root, run = map(Path, (os.environ["EW_ROOT"], os.environ["EW_RUN_DIR"]))
    page = (root / "assets/P076/fixture.html").read_text()
    site = run / "site"
    site.mkdir()
    (site / "fixture.html").write_text(page)
    (site / "control.html").write_text(page.replace("state.textContent = 'confirmed';", ""))
    handler = partial(SimpleHTTPRequestHandler, directory=site)
    with ThreadingHTTPServer(("127.0.0.1", 0), handler) as server:
        thread = Thread(target=server.serve_forever, daemon=True)
        thread.start()
        origin = f"http://127.0.0.1:{server.server_port}"
        try:
            normal = await run_case(origin + "/fixture.html", run / "normal")
            control = await run_case(origin + "/control.html", run / "control")
        finally:
            server.shutdown()
            thread.join()
    assert (normal, control) == ("idle|confirmed", "idle|idle"), (normal, control)
    metrics = {"normal": normal, "control": control, "model": "pydantic-ai FunctionModel fixed tool responses"}
    (run / "result.json").write_text(json.dumps(metrics, indent=2) + "\n")
    print(json.dumps(metrics))


if __name__ == "__main__":
    asyncio.run(main())
