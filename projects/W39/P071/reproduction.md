# P071 Crawl4AI 环境和复现

Ubuntu 22.04、Python 3.12、Playwright/Patchright 1.66.1。大型官方轮包经发布摘要核验后装入独立虚拟环境。Chromium Headless Shell 使用锁定运行库对应修订号 1260。全过程在隔离回环网络上运行。

以本地动态 HTML 复现 README 的 CSS 结构化提取。真实 Chromium 执行 JavaScript 后，返回 HTTP 200 并提取 `calibration plate` 与数量 `3`。课程回归另外捕获缺页 HTTP 404。原版 Markdown 处理测试 11 项通过。

最初极简页面被应用的内容检测器标为无有效内容，夹具加入明确的页面标题和用途说明后通过，保留原应用检测行为。网页由当前命令临时提供，退出后关闭。

```bash
bash projects/W39/P071/verify.sh official
bash projects/W39/P071/verify.sh upstream-test
bash projects/W39/P071/verify.sh contract
```

## 本次验收证据

| 阶段 | 命令 | 输出 | 退出码 |
| --- | --- | --- | --- |
| 环境 | [命令](../../../runs/W39/P071/20261230T024337Z-env.1mCQ3S/argv.sh) | [输出](../../../runs/W39/P071/20261230T024337Z-env.1mCQ3S/python.txt) | [退出码](../../../runs/W39/P071/20261230T024337Z-env.1mCQ3S/exit-code.txt) |
| 官方案例 | [命令](../../../runs/W39/P071/20261230T024900Z-official.w9rIVd/argv.sh) | [输出](../../../runs/W39/P071/20261230T024900Z-official.w9rIVd/metrics.json) | [退出码](../../../runs/W39/P071/20261230T024900Z-official.w9rIVd/exit-code.txt) |
| 上游测试 | [命令](../../../runs/W39/P071/20261230T024648Z-upstream-test.8JGlZ4/argv.sh) | [输出](../../../runs/W39/P071/20261230T024648Z-upstream-test.8JGlZ4/stdout.log) | [退出码](../../../runs/W39/P071/20261230T024648Z-upstream-test.8JGlZ4/exit-code.txt) |
| 课程断言 | [命令](../../../runs/W39/P071/20261230T024903Z-contract.yMco7P/argv.sh) | [输出](../../../runs/W39/P071/20261230T024903Z-contract.yMco7P/metrics.json) | [退出码](../../../runs/W39/P071/20261230T024903Z-contract.yMco7P/exit-code.txt) |
