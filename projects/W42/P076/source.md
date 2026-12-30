# W42 P076 Browser Use 源码导读

固定提交 `fb2d8d0d31b2ad1203c291c9f304a53e833d360f`。源码采用 MIT 许可。 [上游仓库](https://github.com/browser-use/browser-use/tree/fb2d8d0d31b2ad1203c291c9f304a53e833d360f) · [LICENSE](../../../upstream/W42/P076/LICENSE)

## 调用链

1. README 的本地用法将模型对象和 `Browser('chromium')` 注入 `Agent`。`Agent.run()` 初始化浏览器、管理会话生命周期和结果对象。 [README.md 第 149 行](../../../upstream/W42/P076/README.md#L149) · [agent/service.py 第 452 行](../../../upstream/W42/P076/browser_use/agent/service.py#L452)
2. `Browser.start()` 按浏览器模式分流，本例的 `_start()` 从显式可执行文件启动独立 Chromium，然后将本地 CDP 端点交给具名 browser-harness daemon。`LocalBrowser._start()` 建立临时配置并读取 DevTools 端点，`Browser.stop()` 回收浏览器生命周期资源。 [browser/browser.py 第 739 行](../../../upstream/W42/P076/browser_use/browser/browser.py#L739) · [browser/browser.py 第 941 行](../../../upstream/W42/P076/browser_use/browser/browser.py#L941) · [browser/local.py 第 412 行](../../../upstream/W42/P076/browser_use/browser/local.py#L412) · [browser/browser.py 第 1173 行](../../../upstream/W42/P076/browser_use/browser/browser.py#L1173)
3. Agent 工具调用 `python` 把代码交给独立 REPL 进程，`new_tab()` 和 `js()` 发起 CDP 操作，从页面 DOM 读取点击前后的状态。`finish_from_repl` 从同一个 REPL 会话取值并结束任务。 [agent/loop.py 第 188 行](../../../upstream/W42/P076/browser_use/agent/loop.py#L188) · [repl/session.py 第 368 行](../../../upstream/W42/P076/browser_use/repl/session.py#L368) · [agent/loop.py 第 349 行](../../../upstream/W42/P076/browser_use/agent/loop.py#L349)

## 上游测试

`test_local_browser.py` 覆盖真实浏览器的空配置、标签页数量、下载工作目录、两个浏览器独立以及显式配置目录正常关闭后的 Cookie 持久化。上游 `conftest.py` 以 `FunctionModel` 重放工具调用。本轮按同一模式构造本地页面点击的正负对照。 [测试用例第 618 行](../../../upstream/W42/P076/tests/ci/test_local_browser.py#L618) · [模型夹具第 144 行](../../../upstream/W42/P076/tests/ci/conftest.py#L144) · [复现记录](reproduction.md)
