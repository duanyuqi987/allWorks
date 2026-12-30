# P077 Playwright MCP 源码导读

锁定提交 `75f4181ec2bb2517c8483f28540f4d7805a589e8`，从同提交 npm 锁文件得到 Playwright 和浏览器的对应版本。

| 文件 | 调用链 |
| --- | --- |
| [命令入口](../../../upstream/W42/P077/cli.js#L29) | 使用 Playwright 的 MCP 命令装配选项，将本地 stdio 连接接入 MCP 工具。 |
| [程序化入口](../../../upstream/W42/P077/index.js) | 调用既有 Playwright 包内的 MCP 实现，使 CLI 与程序化接入共享浏览器会话逻辑。 |
| [配置测试](../../../upstream/W42/P077/tests/cli.spec.ts) | 验证浏览器安装子命令与 README 声明的环境变量，包括沙箱配置的解释。 |

浏览器工具返回标题与快照引用，较新的运行库把页面快照本体写入运行目录。
