# P065 上游源码索引

课程周次 W37。真实提交为 dd0cc4e44a210ef5e286f5f2c62f54ac909bc502，Git 树有 1945 条文件或子模块记录。

[固定提交](https://github.com/openai/openai-agents-python/tree/dd0cc4e44a210ef5e286f5f2c62f54ac909bc502) · [课程阅读要求](../../../inputs/EmbodiedAI_95_Labs_48Weeks/weeks/W37/P065_openai-agents-python/SOURCE_MAP.md)

以下入口来自该提交的文件树。调用链、可运行用例与测试结果见各项目验收记录。

## 课程提及路径

- [src/agents/agent.py](https://github.com/openai/openai-agents-python/blob/dd0cc4e44a210ef5e286f5f2c62f54ac909bc502/src/agents/agent.py)
- [src/agents/run.py](https://github.com/openai/openai-agents-python/blob/dd0cc4e44a210ef5e286f5f2c62f54ac909bc502/src/agents/run.py)

本类识别 2 条。

## 依赖与许可证

- [LICENSE](https://github.com/openai/openai-agents-python/blob/dd0cc4e44a210ef5e286f5f2c62f54ac909bc502/LICENSE)
- [Makefile](https://github.com/openai/openai-agents-python/blob/dd0cc4e44a210ef5e286f5f2c62f54ac909bc502/Makefile)
- [pyproject.toml](https://github.com/openai/openai-agents-python/blob/dd0cc4e44a210ef5e286f5f2c62f54ac909bc502/pyproject.toml)
- [README.md](https://github.com/openai/openai-agents-python/blob/dd0cc4e44a210ef5e286f5f2c62f54ac909bc502/README.md)

本类识别 4 条。

## 官方示例线索

- [examples/__init__.py](https://github.com/openai/openai-agents-python/blob/dd0cc4e44a210ef5e286f5f2c62f54ac909bc502/examples/__init__.py)
- [examples/auto_mode.py](https://github.com/openai/openai-agents-python/blob/dd0cc4e44a210ef5e286f5f2c62f54ac909bc502/examples/auto_mode.py)
- [examples/run_examples.py](https://github.com/openai/openai-agents-python/blob/dd0cc4e44a210ef5e286f5f2c62f54ac909bc502/examples/run_examples.py)
- [examples/web_search_utils.py](https://github.com/openai/openai-agents-python/blob/dd0cc4e44a210ef5e286f5f2c62f54ac909bc502/examples/web_search_utils.py)
- [examples/a2a/after_approval.py](https://github.com/openai/openai-agents-python/blob/dd0cc4e44a210ef5e286f5f2c62f54ac909bc502/examples/a2a/after_approval.py)
- [examples/a2a/application_context.py](https://github.com/openai/openai-agents-python/blob/dd0cc4e44a210ef5e286f5f2c62f54ac909bc502/examples/a2a/application_context.py)
- [examples/a2a/approval.py](https://github.com/openai/openai-agents-python/blob/dd0cc4e44a210ef5e286f5f2c62f54ac909bc502/examples/a2a/approval.py)
- [examples/a2a/approval_progress.py](https://github.com/openai/openai-agents-python/blob/dd0cc4e44a210ef5e286f5f2c62f54ac909bc502/examples/a2a/approval_progress.py)
- [examples/a2a/basic.py](https://github.com/openai/openai-agents-python/blob/dd0cc4e44a210ef5e286f5f2c62f54ac909bc502/examples/a2a/basic.py)
- [examples/a2a/cancel.py](https://github.com/openai/openai-agents-python/blob/dd0cc4e44a210ef5e286f5f2c62f54ac909bc502/examples/a2a/cancel.py)
- [examples/a2a/conversation.py](https://github.com/openai/openai-agents-python/blob/dd0cc4e44a210ef5e286f5f2c62f54ac909bc502/examples/a2a/conversation.py)
- [examples/a2a/custom_input.py](https://github.com/openai/openai-agents-python/blob/dd0cc4e44a210ef5e286f5f2c62f54ac909bc502/examples/a2a/custom_input.py)

本类识别 296 条。

## 测试与持续集成线索

- [tests/__init__.py](https://github.com/openai/openai-agents-python/blob/dd0cc4e44a210ef5e286f5f2c62f54ac909bc502/tests/__init__.py)
- [tests/_fake_workspace_paths.py](https://github.com/openai/openai-agents-python/blob/dd0cc4e44a210ef5e286f5f2c62f54ac909bc502/tests/_fake_workspace_paths.py)
- [tests/conftest.py](https://github.com/openai/openai-agents-python/blob/dd0cc4e44a210ef5e286f5f2c62f54ac909bc502/tests/conftest.py)
- [tests/model_test_helpers.py](https://github.com/openai/openai-agents-python/blob/dd0cc4e44a210ef5e286f5f2c62f54ac909bc502/tests/model_test_helpers.py)
- [tests/test_agent_as_tool.py](https://github.com/openai/openai-agents-python/blob/dd0cc4e44a210ef5e286f5f2c62f54ac909bc502/tests/test_agent_as_tool.py)
- [tests/test_agent_as_tool_callback_validation.py](https://github.com/openai/openai-agents-python/blob/dd0cc4e44a210ef5e286f5f2c62f54ac909bc502/tests/test_agent_as_tool_callback_validation.py)
- [tests/test_agent_as_tool_output_guardrails.py](https://github.com/openai/openai-agents-python/blob/dd0cc4e44a210ef5e286f5f2c62f54ac909bc502/tests/test_agent_as_tool_output_guardrails.py)
- [tests/test_agent_clone_shallow_copy.py](https://github.com/openai/openai-agents-python/blob/dd0cc4e44a210ef5e286f5f2c62f54ac909bc502/tests/test_agent_clone_shallow_copy.py)
- [tests/test_agent_config.py](https://github.com/openai/openai-agents-python/blob/dd0cc4e44a210ef5e286f5f2c62f54ac909bc502/tests/test_agent_config.py)
- [tests/test_agent_hooks.py](https://github.com/openai/openai-agents-python/blob/dd0cc4e44a210ef5e286f5f2c62f54ac909bc502/tests/test_agent_hooks.py)
- [tests/test_agent_instructions_signature.py](https://github.com/openai/openai-agents-python/blob/dd0cc4e44a210ef5e286f5f2c62f54ac909bc502/tests/test_agent_instructions_signature.py)
- [tests/test_agent_llm_hooks.py](https://github.com/openai/openai-agents-python/blob/dd0cc4e44a210ef5e286f5f2c62f54ac909bc502/tests/test_agent_llm_hooks.py)

本类识别 510 条。
