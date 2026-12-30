"""在回环网络上浏览动态页面，用上游 CSS 规则抽取结构化记录。"""

import asyncio
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import json
import os
from pathlib import Path
import sys
from threading import Thread

from crawl4ai import AsyncWebCrawler, BrowserConfig, CacheMode, CrawlerRunConfig, JsonCssExtractionStrategy


SCHEMA = {"name": "inventory", "baseSelector": "article.entry", "fields": [
    {"name": "part", "selector": ".part", "type": "text"},
    {"name": "quantity", "selector": ".quantity", "type": "text"},
]}


async def extract(base, phase):
    """执行官方 CSS 示例链路，并在独立回归中核对缺失页面。"""
    config = CrawlerRunConfig(cache_mode=CacheMode.BYPASS, extraction_strategy=JsonCssExtractionStrategy(SCHEMA))
    browser = BrowserConfig(headless=True)
    browser.chrome_channel = ""
    async with AsyncWebCrawler(config=browser) as crawler:
        found = await crawler.arun(url=base + "/", config=config)
        assert found.success and found.status_code == 200, (found.status_code, found.error_message)
        records = json.loads(found.extracted_content)
        assert records == [{"part": "calibration plate", "quantity": "3"}], records
        output = {"records": records, "status": found.status_code}
        if phase == "contract":
            missing = await crawler.arun(url=base + "/missing.html", config=config)
            assert missing.status_code == 404, missing.status_code
            output["missing_status"] = missing.status_code
        return output


def main():
    """启动只在本次运行有效的本地页面，退出前关闭服务。"""
    run = Path(os.environ["EW_RUN_DIR"])
    fixture = run / "fixture"
    fixture.mkdir()
    (fixture / "index.html").write_text(
        "<!doctype html><title>Workcell inventory</title>"
        "<h1>Optical calibration inventory</h1><p>The calibration workcell uses a numbered plate for "
        "repeatable checks of the camera mount and measurement reference. This fixture identifies "
        "the part stored on the optical bench. The quantity shown below is loaded after page startup."
        "</p><main></main><script>document.querySelector('main').innerHTML='<article class=entry>"
        "<span class=part>calibration plate</span><span class=quantity>3</span></article>';"
        "</script>"
    )
    handler = partial(SimpleHTTPRequestHandler, directory=str(fixture))
    with ThreadingHTTPServer(("127.0.0.1", 0), handler) as server:
        runner = Thread(target=server.serve_forever)
        runner.start()
        try:
            data = asyncio.run(extract(f"http://127.0.0.1:{server.server_port}", sys.argv[1]))
        finally:
            server.shutdown()
            runner.join()
    output = json.dumps(data)
    (run / "metrics.json").write_text(output + "\n")
    print(output)


if __name__ == "__main__":
    main()
