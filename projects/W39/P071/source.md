# P071 Crawl4AI 源码导读

锁定提交 `ae5bf8403c68688cd2893b5890d32d4dda7cfb19`。运行加载 Chromium、CSS 抽取和 Markdown 的同一固定源码。

| 文件 | 调用链 |
| --- | --- |
| [官方结构化抓取示例](../../../upstream/W39/P071/README.md#L348) | 启动真浏览器，使用 `JsonCssExtractionStrategy` 根据选择器返回结构化结果。 |
| [抓取入口](../../../upstream/W39/P071/crawl4ai/async_webcrawler.py#L218) | 组织浏览器请求、内容处理、策略选择与结果组装。 |
| [Chromium 启动](../../../upstream/W39/P071/crawl4ai/browser_manager.py#L1126) | 根据已装浏览器与启动配置建立实际浏览器进程。 |
| [结构化抽取策略](../../../upstream/W39/P071/crawl4ai/extraction_strategy.py) | 对选择器匹配的记录执行文本与子元素字段提取。 |
