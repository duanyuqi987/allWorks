# P080 Mobile MCP 环境和复现

Ubuntu 22.04 和 Node.js 24，锁文件安装后编译实际 stdio 服务。在独立网络和进程空间中完成 MCP `initialize`、`tools/list`，调用 README 推荐的起始工具 `mobile_list_available_devices`。本机无 Android 或 iOS 测试设备，实际结果为空设备数组。原生枚举和工具声明的上游测试 3 项通过，第二次真实协议调用成功。此处的课程案例仅覆盖启动、协议和设备发现，移动应用 UI 动作仍需要设备或模拟器。

工作区路径超过本机 Unix socket 的长度限制，复跑为本地 CLI 指定短临时目录，运行后证据归入当前运行目录。

```bash
bash projects/W43/P080/verify.sh official
bash projects/W43/P080/verify.sh upstream-test
bash projects/W43/P080/verify.sh contract
```

## 本次验收证据

| 阶段 | 命令 | 输出 | 退出码 |
| --- | --- | --- | --- |
| 环境 | [命令](../../../runs/W43/P080/20261230T021117Z-env.w8XZeg/argv.sh) | [输出](../../../runs/W43/P080/20261230T021117Z-env.w8XZeg/stdout.log) | [退出码](../../../runs/W43/P080/20261230T021117Z-env.w8XZeg/exit-code.txt) |
| 官方案例 | [命令](../../../runs/W43/P080/20261230T023256Z-official.wxkZbo/argv.sh) | [输出](../../../runs/W43/P080/20261230T023256Z-official.wxkZbo/metrics.json) | [退出码](../../../runs/W43/P080/20261230T023256Z-official.wxkZbo/exit-code.txt) |
| 上游测试 | [命令](../../../runs/W43/P080/20261230T022736Z-upstream-test.27ngOD/argv.sh) | [输出](../../../runs/W43/P080/20261230T022736Z-upstream-test.27ngOD/stdout.log) | [退出码](../../../runs/W43/P080/20261230T022736Z-upstream-test.27ngOD/exit-code.txt) |
| 课程断言 | [命令](../../../runs/W43/P080/20261230T022755Z-contract.IZJOUq/argv.sh) | [输出](../../../runs/W43/P080/20261230T022755Z-contract.IZJOUq/metrics.json) | [退出码](../../../runs/W43/P080/20261230T022755Z-contract.IZJOUq/exit-code.txt) |
