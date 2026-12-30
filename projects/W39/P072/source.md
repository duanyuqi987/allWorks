# P072 源码学习记录

上游提交 3ad018d01cdd2227f8e0942c18b199df547503b5。

- 本地路径做格式检测并转为输入流，再交给匹配转换器。 [packages/markitdown/src/markitdown/_markitdown.py:397](https://github.com/microsoft/markitdown/blob/3ad018d01cdd2227f8e0942c18b199df547503b5/packages/markitdown/src/markitdown/_markitdown.py#L397)

- PDF 转换器提取正文和表格布局后生成 Markdown。 [packages/markitdown/src/markitdown/converters/_pdf_converter.py:519](https://github.com/microsoft/markitdown/blob/3ad018d01cdd2227f8e0942c18b199df547503b5/packages/markitdown/src/markitdown/converters/_pdf_converter.py#L519)

- DOCX 转换经 HTML 结构保留标题和文本。 [packages/markitdown/src/markitdown/converters/_docx_converter.py:43](https://github.com/microsoft/markitdown/blob/3ad018d01cdd2227f8e0942c18b199df547503b5/packages/markitdown/src/markitdown/converters/_docx_converter.py#L43)
