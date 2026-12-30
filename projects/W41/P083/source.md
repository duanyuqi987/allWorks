# P083 Cognee 源码导读

固定提交 `847de5bcbb5371ed49cb460c3308b83f1a28ba8a`。以 Enola 代码图路径构建公开示例需要的事实，使用真实 Ladybug 数据库。

| 文件 | 调用链 |
| --- | --- |
| [官方代码图示例](../../../upstream/W41/P083/examples/guides/code_graph_example.py) | 装配 Enola 代码抽取任务，由 pipeline 组织事实和关系入库，再用 `SearchType.CODE` 查找。 |
| [代码图任务](../../../upstream/W41/P083/cognee/tasks/code_graph) | 根据输入源树提取项目和符号事实，将图数据交给数据库存储层。 |
| [搜索入口](../../../upstream/W41/P083/cognee/api/v1/search/search.py#L45) | 根据查询类型和数据集上下文选择确定性图查询路径。 |
| [扩展加载](../../../upstream/W41/P083/cognee_db_workers/_kuzu_helpers.py#L115) | 根据本机 Ladybug 版本选择项目随包扩展，通过绝对文件路径装载。 |
