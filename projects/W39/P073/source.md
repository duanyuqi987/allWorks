# P073 Docling 源码学习记录

固定提交 `1576517131461757620d1acec062f25e3cf16d82`，从源安装分拆后的 docling-slim。课程聚焦于导入 HTML 结构及输出 Markdown。

1. DocumentConverter 根据 InputFormat 及允许格式表选择后端，并为输入建立转换状态。 [转换入口](https://github.com/docling-project/docling/blob/1576517131461757620d1acec062f25e3cf16d82/docling/document_converter.py#L564)
2. HTMLDocumentBackend 使用 BeautifulSoup 解析 HTML 结构，保留标题、正文及表格节点。示例的表头计入 DoclingDocument 表格行数。 [HTML 后端](https://github.com/docling-project/docling/blob/1576517131461757620d1acec062f25e3cf16d82/docling/backend/html_backend.py#L688)
3. 上游测试创建短 HTML 夹具，对公式、代码或超链接结构分别做断言。课程加入 3 行 2 列的清单和一种未知 MIME 的输入，检查 markdown 与 skipped 状态。 [上游 HTML 测试](https://github.com/docling-project/docling/blob/1576517131461757620d1acec062f25e3cf16d82/tests/test_backend_html.py#L57)
