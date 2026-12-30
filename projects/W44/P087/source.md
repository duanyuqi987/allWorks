# P087 E2B 源码导读

固定提交 `3b5bddd7d9c47439c782a8e32d32eaf6b977c5d4`。本轮部署 Python SDK。

| 文件 | 调用链 |
| --- | --- |
| [公开同步 API](../../../upstream/W44/P087/packages/python-sdk/e2b/sandbox_sync/main.py#L1311) | `Sandbox.create` 解析连接参数，调用控制平面并创建包含沙箱 ID 与 SDK 客户端的对象。 |
| [沙箱创建请求](../../../upstream/W44/P087/packages/python-sdk/e2b/sandbox_sync/sandbox_api.py#L246) | 组装模板、超时等请求字段，再将返回内容反序列化。 |
| [连接配置](../../../upstream/W44/P087/packages/python-sdk/e2b/connection_config.py#L317) | 解析客户端入口、请求时限、服务域名和协议。 |
| [传输原始测试](../../../upstream/W44/P087/packages/python-sdk/tests/test_api_client_transport.py) | 使用本地 HTTP 回显服务验证鉴权头、代理、连接池共享与释放可复现。 |
