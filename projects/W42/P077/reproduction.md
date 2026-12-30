# P077 Playwright MCP 环境和复现

Ubuntu 22.04、Node.js 24，按仓库 npm 锁文件安装运行库。下载该版本要求的 Chromium Headless Shell，修订号 1260。[浏览器记录](../../../runs/W42/P077/20261230T023311Z-build.4pwpKV/stdout.log)

按照 README 的 stdio 启动方式，客户端实际调用 `browser_navigate`。正向页面标题为 `AllWorks Browser Fixture`，真实无障碍树中出现 `Local calibration sample` 标题。负向测试请求本机缺失页，浏览器快照出现预期错误页标题。上游 CLI 测试 2 项通过。运行在独立回环网络与临时浏览器会话，仅访问本轮构造的本机页面。

脚本校验实际生成的快照文件，并确保退出前终止测试 HTTP 进程。早期带 PID 命名空间的包装能输出快照，但结束时未及时停止夹具，保存为超时失败证据。

```bash
bash projects/W42/P077/verify.sh official
bash projects/W42/P077/verify.sh upstream-test
bash projects/W42/P077/verify.sh contract
```

## 本次验收证据

| 阶段 | 命令 | 输出 | 退出码 |
| --- | --- | --- | --- |
| 环境 | [命令](../../../runs/W42/P077/20261230T021117Z-env.w7kKL0/argv.sh) | [输出](../../../runs/W42/P077/20261230T021117Z-env.w7kKL0/stdout.log) | [退出码](../../../runs/W42/P077/20261230T021117Z-env.w7kKL0/exit-code.txt) |
| 官方案例 | [命令](../../../runs/W42/P077/20261230T024205Z-official.oCO3Ry/argv.sh) | [输出](../../../runs/W42/P077/20261230T024205Z-official.oCO3Ry/metrics.json) | [退出码](../../../runs/W42/P077/20261230T024205Z-official.oCO3Ry/exit-code.txt) |
| 上游测试 | [命令](../../../runs/W42/P077/20261230T024206Z-upstream-test.Len0pY/argv.sh) | [输出](../../../runs/W42/P077/20261230T024206Z-upstream-test.Len0pY/stdout.log) | [退出码](../../../runs/W42/P077/20261230T024206Z-upstream-test.Len0pY/exit-code.txt) |
| 课程断言 | [命令](../../../runs/W42/P077/20261230T024206Z-contract.nstGAV/argv.sh) | [输出](../../../runs/W42/P077/20261230T024206Z-contract.nstGAV/metrics.json) | [退出码](../../../runs/W42/P077/20261230T024206Z-contract.nstGAV/exit-code.txt) |
