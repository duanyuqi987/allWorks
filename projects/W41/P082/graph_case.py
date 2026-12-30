"""用官方 Graphiti 和 FalkorDB 验证显式事实的写入与分组检索。"""

import asyncio
from datetime import UTC, datetime
import json
import os
from pathlib import Path
import sys

from graphiti_core import Graphiti
from graphiti_core.driver.driver import GraphDriver
from graphiti_core.driver.falkordb_driver import FalkorDriver
from graphiti_core.edges import EntityEdge
from graphiti_core.embedder.client import EmbedderClient
from graphiti_core.nodes import EntityNode


class FixedEmbedder(EmbedderClient):
    """用固定向量隔离官方图数据库接口，避免调用远端模型。"""

    async def create(self, input_data):
        """模拟两个课程词的确定性嵌入。"""
        phrase = input_data if isinstance(input_data, str) else " ".join(input_data)
        return [float("lidar" not in phrase), float("lidar" in phrase)] + [0.0] * 8

    async def create_batch(self, input_data_list):
        """以输入顺序提供批处理结果。"""
        return [await self.create(text) for text in input_data_list]


def make_triplet(group, target):
    """生成一个属于指定工作台的节点和关系三元组。"""
    node = EntityNode(name="calibration", group_id=group)
    object_node = EntityNode(name=target, group_id=group)
    edge = EntityEdge(
        group_id=group, name="USES", fact=f"calibration uses {target}",
        source_node_uuid=node.uuid, target_node_uuid=object_node.uuid,
        created_at=datetime.now(UTC), valid_at=datetime(2026, 12, 30, tzinfo=UTC),
    )
    return node, edge, object_node


async def evaluate(host, phase):
    """使用真实业务调用读取一个事实，并可验证跨组拒绝。"""
    driver = FalkorDriver(host=host, database="workcell")
    graph = Graphiti(graph_driver=driver, embedder=FixedEmbedder())
    try:
        await graph.build_indices_and_constraints()
        recorded = await graph.add_triplet(*make_triplet("workcell", "camera"))
        await graph.add_triplet(*make_triplet("other", "lidar"))
        result = (await graph.search("camera calibration", group_ids=["workcell"])).edges
        assert result and all(edge.group_id == "workcell" for edge in result)
        assert any(edge.uuid == recorded.edges[0].uuid for edge in result)
        output = {"workcell_hits": len(result), "fact": result[0].fact}
        if phase == "contract":
            result = (await graph.search("camera calibration", group_ids=["missing"])).edges
            assert not result, result
            output["unknown_group_hits"] = len(result)
        return output
    finally:
        indexed = [task for task in asyncio.all_tasks()
                   if task.get_coro().__qualname__ == GraphDriver.build_indices_and_constraints.__qualname__]
        if indexed:
            await asyncio.gather(*indexed)
        await graph.close()


if __name__ == "__main__":
    output = json.dumps(asyncio.run(evaluate(sys.argv[1], sys.argv[2])))
    (Path(os.environ["EW_RUN_DIR"]) / "metrics.json").write_text(output + "\n")
    print(output)
