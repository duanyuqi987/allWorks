# P081 GitHub MCP Server 源码导读

官方 2.4.2 的 amd64 二进制已对照发布校验信息。源码固定提交为 `8cdb812846e0f60b09424dcf9f2ce4cc9c12d99f`。

| 文件 | 调用链 |
| --- | --- |
| [服务入口](../../../upstream/W43/P081-2.4.2/cmd/github-mcp-server/main.go#L126) | 读取只读和工具集选项并创建 stdio MCP server。 |
| [工具集和权限说明](../../../upstream/W43/P081-2.4.2/cmd/github-mcp-server/list_scopes.go#L110) | 通过配置构建工具清单，读取每个工具的只读属性。 |
| [原始隔离缓存测试](../../../upstream/W43/P081-2.4.2/pkg/lockdown/lockdown_test.go) | 测试访问可见性缓存对身份的隔离、期限、临时失败后的恢复。 |
