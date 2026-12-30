# P085 Chroma 源码学习记录

课程源码快照 de23e66316caa9edbc571427c9d9e617a8abf458 声明 1.6.0，本机检查 PyPI 时该发行版尚未提供。依执行手册另锁稳定版 1.5.9 对应提交 11f3c7435e71024aa0a2b53710a28d3289d922d1，保留两份真实 checkout。

1. PersistentClient 用本地目录与编排配置创建客户端。示例使用同一独立存储目录再次打开 Collection，通过显式传入嵌入完成检索，避免隐式下载模型。[本地客户端](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/chromadb/__init__.py)
2. Collection.upsert 规范化 ID、文本、元数据与浮点嵌入，再交给 API 持久化。query 接收 query_embeddings、n_results 与 where，按条件构造检索请求。返回第一维按查询批次排列，所以一个请求零条命中形成嵌套空列表。[查询](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/chromadb/api/models/Collection.py#L194) · [写入](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/chromadb/api/models/Collection.py#L497)
3. 上游 API 类型测试验证嵌入函数的返回格式。课程额外验证两条近邻排序、强制元数据筛选、持久化重开和空结果结构。[上游类型断言](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/chromadb/test/api/test_types.py)
