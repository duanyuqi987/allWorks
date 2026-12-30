# W43 P079 CUA 源码导读

课程 checkout `b4d85bcf2c5ac6435def69f0b1a7e4971d96d431`。Python SDK 和 sandbox 包采用 MIT，`cua-spacesd` 桌面服务采用 FSL-1.1-MIT。对应版本的原生 SDK 与桌面服务使用已核验的发布归档。 [上游源码](https://github.com/trycua/cua/tree/b4d85bcf2c5ac6435def69f0b1a7e4971d96d431) · [SDK 许可](../../../upstream/W43/P079/libs/cua/python/LICENSE) · [桌面服务许可](../../../upstream/W43/P079/libs/cua-spacesd/LICENSE)

## 从连接到截图

1. 上游 `spacesd` 指南提供 `Sandbox.connect(url=..., token=...)` 入口。`Sandbox.connect` 解析本地地址并构造上下文，`_sdk.connect_url()` 取得同一进程中的 Rust SDK 实例，注册直连后构建传输。 [spacesd 指南第 31 行](../../../upstream/W43/P079/docs/content/docs/cua-sdk/guides/spacesd.mdx#L31) · [sandbox.py 第 1167 行](../../../upstream/W43/P079/libs/python/cua-sandbox/cua_sandbox/sandbox.py#L1167) · [_sdk.py 第 152 行](../../../upstream/W43/P079/libs/python/cua-sandbox/cua_sandbox/_sdk.py#L152)
2. Python `Screen.screenshot()` 调用传输的 `screenshot()` 并返回编码字节。`EnvTransport.screenshot()` 调用原生 SDK 的 `ComputerService`，桌面服务处理截屏请求，Linux 的 `grab_once()` 用 X11 抓取图像像素。 [screen.py 第 17 行](../../../upstream/W43/P079/libs/python/cua-sandbox/cua_sandbox/interfaces/screen.py#L17) · [transport/env.py 第 366 行](../../../upstream/W43/P079/libs/python/cua-sandbox/cua_sandbox/transport/env.py#L366) · [grpc/computer.rs 第 515 行](../../../upstream/W43/P079/libs/cua-spacesd/crates/cua-spacesd-desktop/src/grpc/computer.rs#L515) · [linux_stream.rs 第 755 行](../../../upstream/W43/P079/libs/cua-spacesd/crates/cua-spacesd-desktop/src/linux_stream.rs#L755)
3. `Shell.run()` 把 `run_command` 结果转换为 `stdout`、`stderr` 和数字退出码。`Files.read_bytes()` 是独立的文件回执路径。本轮用它读取核心版服务调用 X11 抓图后生成的 PNG，额外覆盖两类 RPC。 [shell.py 第 27 行](../../../upstream/W43/P079/libs/python/cua-sandbox/cua_sandbox/interfaces/shell.py#L27) · [files.py 第 99 行](../../../upstream/W43/P079/libs/python/cua-sandbox/cua_sandbox/interfaces/files.py#L99)

静态版面向无桌面的执行环境。上游发布工作流中 GNU 桌面构建检查 glibc 2.31 兼容性，静态发布目标用 `cua_headless` 跳过桌面服务。 [发布工作流第 169 行](../../../upstream/W43/P079/.github/workflows/cd-cua-spacesd.yml#L169) · [build.rs 第 58 行](../../../upstream/W43/P079/libs/cua-spacesd/crates/cua-spacesd/build.rs#L58) · [main.rs 第 855 行](../../../upstream/W43/P079/libs/cua-spacesd/crates/cua-spacesd/src/main.rs#L855)

## 上游测试

`test_images.py` 验证镜像引用、别名和无效后端，`test_redact.py` 验证凭据输出屏蔽。`test_image.py` 和 `test_local_runtime_shape.py` 验证 Python 镜像构造、运行时选择和 CPU/内存参数转发。本轮只运行这些无需外部环境的上游测试。 [镜像测试](../../../upstream/W43/P079/libs/cua/python/tests/test_images.py) · [脱敏测试](../../../upstream/W43/P079/libs/cua/python/tests/test_redact.py) · [运行时参数测试](../../../upstream/W43/P079/libs/python/cua-sandbox/tests/test_local_runtime_shape.py) · [Image 测试](../../../upstream/W43/P079/libs/python/cua-sandbox/tests/test_image.py)
