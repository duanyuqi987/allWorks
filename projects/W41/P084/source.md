# P084 Mem0 源码导读

固定提交和隔离依赖版本见同目录环境锁及验收页。案例沿用 `Memory.from_config → add → search` 公开接口。

| 文件 | 调用链 |
| --- | --- |
| [过滤和载荷构造](../../../upstream/W41/P084/mem0/memory/main.py#L314) | 将用户维度加入向量载荷和查询约束。读取逻辑从相同用户分区查找。 |
| [写入](../../../upstream/W41/P084/mem0/memory/main.py#L760) | `infer=False` 路径直接写入消息和嵌入，不调用 LLM 提取。 |
| [检索](../../../upstream/W41/P084/mem0/memory/main.py#L1393) | 生成查询向量，应用作用域约束并转换命中记录。 |
| [嵌入适配](../../../upstream/W41/P084/mem0/embeddings/openai.py) | 在客户端配置中允许指定 `openai_base_url`，并对 embedding 数量和顺序有明确约束。 |
