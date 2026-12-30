# P066 源码学习记录

上游提交 5069018864d5f07dd862dce5deceed63de5523da。

- StateGraph 定义状态、节点和边，在 compile 后交由执行器管理。 [libs/langgraph/langgraph/graph/state.py:135](https://github.com/langchain-ai/langgraph/blob/5069018864d5f07dd862dce5deceed63de5523da/libs/langgraph/langgraph/graph/state.py#L135)

- interrupt 将恢复所需值放入检查点，而 Command 对同一线程对应挂起位置续接。 [libs/langgraph/langgraph/types.py:969](https://github.com/langchain-ai/langgraph/blob/5069018864d5f07dd862dce5deceed63de5523da/libs/langgraph/langgraph/types.py#L969)

- 上游测试覆盖子图跳转到父图，另跑状态消息合并。 [libs/langgraph/tests/test_parent_command.py:9](https://github.com/langchain-ai/langgraph/blob/5069018864d5f07dd862dce5deceed63de5523da/libs/langgraph/tests/test_parent_command.py#L9)
