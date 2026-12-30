"""验证本地 Temporal 生命周期、Activity 重试和不可重试错误。"""

import asyncio
import json
from datetime import timedelta
import os
from pathlib import Path

from temporalio import activity, workflow
from temporalio.client import Client, WorkflowFailureError
from temporalio.common import RetryPolicy
from temporalio.exceptions import ApplicationError
from temporalio.worker import Worker


@activity.defn
async def receipt(mode: str) -> int:
    """返回当前持久化重试次数，按夹具模拟瞬时与不可重试故障。"""
    attempt = activity.info().attempt
    if mode == "retry" and attempt == 1:
        raise ApplicationError("fixture unavailable once")
    if mode == "reject":
        raise ApplicationError("fixture unavailable", non_retryable=True)
    return attempt


@workflow.defn
class CourseWorkflow:
    """运行有限次的操作，实际将调度和结果写入 Temporal 历史。"""

    @workflow.run
    async def run(self, mode: str) -> int:
        return await workflow.execute_activity(
            receipt, mode, start_to_close_timeout=timedelta(seconds=3),
            retry_policy=RetryPolicy(initial_interval=timedelta(milliseconds=150), maximum_attempts=3),
        )


async def exercise(client):
    """运行三个只写本机测试库的工作流实例。"""
    queue = "allworks-course"
    attempts = {}
    async with Worker(client, task_queue=queue, workflows=[CourseWorkflow], activities=[receipt]):
        for scenario in ("normal", "retry", "reject"):
            try:
                attempts[scenario] = await client.execute_workflow(
                    CourseWorkflow.run, scenario, id=f"course-{scenario}", task_queue=queue,
                    execution_timeout=timedelta(seconds=12),
                )
            except WorkflowFailureError:
                attempts[scenario] = "failed"
    return attempts


async def main():
    """检查成功、重试成功和失败三种终态。"""
    client = await Client.connect("127.0.0.1:17233")
    attempts = await exercise(client)
    assert attempts == {"normal": 1, "retry": 2, "reject": "failed"}, attempts
    output = json.dumps(attempts)
    (Path(os.environ["EW_RUN_DIR"]) / "metrics.json").write_text(output + "\n")
    print(output)


if __name__ == "__main__":
    asyncio.run(main())
