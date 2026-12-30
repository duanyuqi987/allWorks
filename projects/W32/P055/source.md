# P055 Ollama 源码导读

使用上游标签 `v0.40.26`，提交 `e26e8ad74e547a85e3c723c7410cee2ffe87cedf`。原始默认分支仍有独立 Git 快照。

| 文件 | 调用链 |
| --- | --- |
| [GGUF 导入说明](../../../upstream/W32/P055-0.40.26/docs/import.mdx#L37) | 通过 Modelfile 指定本机 GGUF，由 `ollama create` 保存层和模型清单。 |
| [创建处理器](../../../upstream/W32/P055-0.40.26/server/create.go#L72) | 解析创建请求、构建模型层、写入名称和摘要对应关系。 |
| [流式处理与调度](../../../upstream/W32/P055-0.40.26/server/routes.go) | 聊天路由交给调度器装载 runner，按行发送 JSON 片段并在结束帧写入统计。 |
| [Go API 测试](../../../upstream/W32/P055-0.40.26/api/client_test.go) | 验证正常流、错误响应、截断的 JSON 及结束帧判定。 |

原生构建固定 llama.cpp `b13665`，提交 `868803eb50d0c014f8c68a6ab94a877e90920416`。Ollama 随仓兼容补丁应用于独立依赖目录。
