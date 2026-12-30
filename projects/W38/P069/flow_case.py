"""实际运行 CrewAI Flow 的启动、监听和 SQLite 恢复。"""

import json
import os
from pathlib import Path
import sys

from crewai.flow.flow import Flow, FlowState, listen, start
from crewai.flow.persistence import persist
from crewai.flow.persistence.sqlite import SQLiteFlowPersistence


database = SQLiteFlowPersistence(str(Path(os.environ["EW_RUN_DIR"]) / "flow.sqlite"))


class State(FlowState):
    count: int = 0


@persist(database)
class InventoryFlow(Flow[State]):
    """按依赖顺序计数，并由 Flow 管理每步结束时的持久化。"""

    @start()
    def register(self):
        """录入两件待核对部件。"""
        self.state.count += 2
        return self.state.count

    @listen(register)
    def verify(self, registered):
        """增加核对项并返回最终部件数。"""
        assert registered == self.state.count
        self.state.count += 1
        return self.state.count


def main():
    """证明同一任务 ID 能恢复状态，新的任务拥有独立计数。"""
    first = InventoryFlow()
    assert first.kickoff() == 3
    state_id = first.state.id
    assert database.load_state(state_id)["count"] == 3
    metrics = {"steps": 2, "count": 3}
    if sys.argv[1] == "contract":
        resumed = InventoryFlow()
        assert resumed.kickoff(inputs={"id": state_id}) == 6
        assert database.load_state(state_id)["count"] == 6
        distinct = InventoryFlow()
        assert distinct.kickoff() == 3 and distinct.state.id != state_id
        metrics.update({"resumed_count": 6, "new_count": 3})
    line = json.dumps(metrics)
    (Path(os.environ["EW_RUN_DIR"]) / "metrics.json").write_text(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
