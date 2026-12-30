# P082 Graphiti 源码导读

固定提交 `c346d22d73bc821517a840f84d72c9a451fe1fc3`。示例采用官方 FalkorDB 驱动和显式三元组接口。

| 文件 | 调用链 |
| --- | --- |
| [官方 FalkorDB 快速入门](../../../upstream/W41/P082/examples/quickstart/quickstart_falkordb.py) | 初始化驱动、建立索引并按分组查找边。 |
| [显式三元组写入](../../../upstream/W41/P082/graphiti_core/graphiti.py#L2187) | 统一验证三元组所属分组、整理节点和边、生成嵌入并持久化。 |
| [混合检索](../../../upstream/W41/P082/graphiti_core/graphiti.py#L2055) | 按分组和查询范围检索，返回 `SearchResults`，其中 `edges` 是关系结果。 |
| [数据库驱动](../../../upstream/W41/P082/graphiti_core/driver/falkordb_driver.py#L140) | 分组路由到对应 FalkorDB 图，业务接口与数据库操作分离。 |
