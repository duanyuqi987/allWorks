"""用公开示例的 Enola 流程索引两段合成 Python 源码。"""

import asyncio
import json
from pathlib import Path
import subprocess
import sys

import cognee
from cognee import SearchType
from cognee.tasks.code_graph import get_code_graph_tasks


def create_fixture():
    """建立全新的 Python 样例树，为代码图收集符号和调用关系。"""
    sample = Path("fixture").resolve()
    sample.mkdir()
    (sample / "pyproject.toml").write_text('[project]\nname = "calibration-fixture"\nversion = "0.0.1"\n')
    (sample / "measurement.py").write_text(
        'def calibrate_fixture(offset: float) -> float:\n'
        '    return offset + 0.5\n\n'
        'def read_fixture() -> float:\n'
        '    return calibrate_fixture(1.0)\n'
    )
    subprocess.run(["git", "init", "-q", str(sample)], check=True)
    return sample


async def graph_query(operation, **params):
    """通过固定数据集上的公开 SearchType.CODE 入口读取事实。"""
    return await cognee.search(
        query_type=SearchType.CODE, query_text="", datasets=["allworks-code"],
        code_query={"operation": operation, **params},
    )


async def main():
    """复现 Enola 事实导入，确认符号可查和架构图可导出。"""
    source = str(create_fixture())
    await cognee.run_custom_pipeline(
        tasks=get_code_graph_tasks(source), data=source, dataset="allworks-code",
        pipeline_name="allworks_code_graph", skip_connection_test=True,
    )
    facts = await graph_query("query_facts", kinds=["module", "symbol"], limit=20)
    serialized = json.dumps(facts, default=str, ensure_ascii=False)
    assert "calibrate_fixture" in serialized and "read_fixture" in serialized, serialized
    Path("facts.json").write_text(serialized + "\n")
    metrics = {"calibrate_symbol": True, "read_symbol": True}
    if sys.argv[1] == "contract":
        architecture = await graph_query("architecture", max_nodes=20)
        encoded = json.dumps(architecture, default=str, ensure_ascii=False)
        diagram = architecture[0]["search_result"]["diagram"]
        assert diagram["format"] == "mermaid" and diagram["nodes"] > 0, diagram
        assert "flowchart" in diagram["source"], diagram
        Path("architecture.json").write_text(encoded + "\n")
        metrics["mermaid_export"] = True
    output = json.dumps(metrics)
    Path("metrics.json").write_text(output + "\n")
    print(output)


if __name__ == "__main__":
    asyncio.run(main())
