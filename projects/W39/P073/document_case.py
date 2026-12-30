"""用 Docling 官方转换入口验证 HTML 到 Markdown 的结构保留。"""

from io import BytesIO
import json
import os
from pathlib import Path

from docling.datamodel.base_models import ConversionStatus, DocumentStream, InputFormat
from docling.document_converter import DocumentConverter


def make_input():
    """提供固定的小型标题加两列表格。"""
    html = b"""<!doctype html>
<html lang="en"><head><title>Workcell</title></head><body>
<h1>Workcell inventory</h1>
<table><thead><tr><th>Item</th><th>Count</th></tr></thead>
<tbody><tr><td>Camera</td><td>2</td></tr><tr><td>Fixture</td><td>1</td></tr></tbody>
</table></body></html>"""
    return DocumentStream(name="inventory.html", stream=BytesIO(html)), html


def main():
    """记录真实输出与不支持的输入状态。"""
    destination = Path(os.environ["EW_RUN_DIR"])
    converter = DocumentConverter(allowed_formats=[InputFormat.HTML])
    source, html = make_input()
    (destination / "inventory.html").write_bytes(html)
    converted = converter.convert(source)
    assert converted.status == ConversionStatus.SUCCESS
    document = converted.document
    markdown = document.export_to_markdown()
    assert all(item in markdown for item in ("Workcell inventory", "Camera", "Fixture")), markdown
    (table,) = document.tables
    assert (table.data.num_rows, table.data.num_cols) == (3, 2)
    invalid = converter.convert(DocumentStream(name="invalid.xyz", stream=BytesIO(b"unknown")),
                                raises_on_error=False)
    assert invalid.status != ConversionStatus.SUCCESS
    (destination / "inventory.md").write_text(markdown + "\n")
    metrics = {"rows": table.data.num_rows, "columns": table.data.num_cols,
               "invalid_format_status": invalid.status.value}
    (destination / "metrics.json").write_text(json.dumps(metrics) + "\n")
    print(json.dumps(metrics))


if __name__ == "__main__":
    main()
