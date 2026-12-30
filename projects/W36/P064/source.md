# W36 P064 Reachy Mini Conversation App 源码分析

固定提交 `2679150eefca398121e6d8685977dd139aee73b0`。本地运行验证由官方 Reachy Mini SDK、对话应用和本机 WebSocket 测试端组成。SDK 的 `--sim` 启动实际 MuJoCo，应用使用官方本地会话和 UI 入口。 [上游说明](https://github.com/pollen-robotics/reachy_mini_conversation_app/tree/2679150eefca398121e6d8685977dd139aee73b0)

| 源码位置 | 调用与数据边界 |
| --- | --- |
| `src/reachy_mini_conversation_app/main.py:98,113,170,196` | `main()` 解析参数后进入 `run()`。`run()` 读取实例配置，建立 SDK、`MovementManager` 和 `ToolDependencies`，可由外部传入已连接的 SDK 对象。此次在官方模拟器上用此入口执行 `--ui --no-camera`。 [应用入口](https://github.com/pollen-robotics/reachy_mini_conversation_app/blob/2679150eefca398121e6d8685977dd139aee73b0/src/reachy_mini_conversation_app/main.py#L113) |
| `src/reachy_mini_conversation_app/console.py:630,707,956,1127` | `LocalStream` 注册 UI 静态资源和 JSON-RPC。`conversation.status` 汇总会话和设置，`conversation.say` 检查输入文本，再由监听任务协调录音、播放及 WebSocket 后端。本次 UI 和 RPC 真跑，音频硬件禁用。 [UI 和 RPC](https://github.com/pollen-robotics/reachy_mini_conversation_app/blob/2679150eefca398121e6d8685977dd139aee73b0/src/reachy_mini_conversation_app/console.py#L630) |
| `src/reachy_mini_conversation_app/huggingface_realtime.py:1239,1252,1284` | `HuggingFaceRealtimeHandler` 建立直连 WebSocket，推送 `session.update`，启动工具任务并排队生成问候。本次使用协议测试端接收真实请求，发送空响应确认。 [后端会话](https://github.com/pollen-robotics/reachy_mini_conversation_app/blob/2679150eefca398121e6d8685977dd139aee73b0/src/reachy_mini_conversation_app/huggingface_realtime.py#L1239) |
| `src/reachy_mini_conversation_app/settings_store.py:114,120,139` | 读取、合并、保存实例设置，再写入运行时配置。验证环境将实例配置和缓存落在本次 `runs/` 下，测试数据使用临时目录。 [配置存储](https://github.com/pollen-robotics/reachy_mini_conversation_app/blob/2679150eefca398121e6d8685977dd139aee73b0/src/reachy_mini_conversation_app/settings_store.py#L114) |
