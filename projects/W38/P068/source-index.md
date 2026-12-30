# P068 上游源码索引

课程周次 W38。真实提交为 c4e2fbddae79fc6aa7a13b61095af98494dbb090，Git 树有 765 条文件或子模块记录。

[固定提交](https://github.com/stanfordnlp/dspy/tree/c4e2fbddae79fc6aa7a13b61095af98494dbb090) · [课程阅读要求](../../../inputs/EmbodiedAI_95_Labs_48Weeks/weeks/W38/P068_dspy/SOURCE_MAP.md)

以下入口来自该提交的文件树。调用链、可运行用例与测试结果见各项目验收记录。

## 课程提及路径

- [dspy/clients/__init__.py](https://github.com/stanfordnlp/dspy/blob/c4e2fbddae79fc6aa7a13b61095af98494dbb090/dspy/clients/__init__.py)
- [dspy/clients/_http.py](https://github.com/stanfordnlp/dspy/blob/c4e2fbddae79fc6aa7a13b61095af98494dbb090/dspy/clients/_http.py)
- [dspy/clients/_litellm.py](https://github.com/stanfordnlp/dspy/blob/c4e2fbddae79fc6aa7a13b61095af98494dbb090/dspy/clients/_litellm.py)
- [dspy/clients/backend_selection.py](https://github.com/stanfordnlp/dspy/blob/c4e2fbddae79fc6aa7a13b61095af98494dbb090/dspy/clients/backend_selection.py)
- [dspy/clients/base_lm.py](https://github.com/stanfordnlp/dspy/blob/c4e2fbddae79fc6aa7a13b61095af98494dbb090/dspy/clients/base_lm.py)
- [dspy/clients/cache.py](https://github.com/stanfordnlp/dspy/blob/c4e2fbddae79fc6aa7a13b61095af98494dbb090/dspy/clients/cache.py)
- [dspy/clients/call_context.py](https://github.com/stanfordnlp/dspy/blob/c4e2fbddae79fc6aa7a13b61095af98494dbb090/dspy/clients/call_context.py)
- [dspy/clients/call_result.py](https://github.com/stanfordnlp/dspy/blob/c4e2fbddae79fc6aa7a13b61095af98494dbb090/dspy/clients/call_result.py)
- [dspy/clients/capabilities.py](https://github.com/stanfordnlp/dspy/blob/c4e2fbddae79fc6aa7a13b61095af98494dbb090/dspy/clients/capabilities.py)
- [dspy/clients/costs.py](https://github.com/stanfordnlp/dspy/blob/c4e2fbddae79fc6aa7a13b61095af98494dbb090/dspy/clients/costs.py)
- [dspy/clients/disk_serialization.py](https://github.com/stanfordnlp/dspy/blob/c4e2fbddae79fc6aa7a13b61095af98494dbb090/dspy/clients/disk_serialization.py)
- [dspy/clients/embedding.py](https://github.com/stanfordnlp/dspy/blob/c4e2fbddae79fc6aa7a13b61095af98494dbb090/dspy/clients/embedding.py)

本类识别 86 条。

## 依赖与许可证

- [LICENSE](https://github.com/stanfordnlp/dspy/blob/c4e2fbddae79fc6aa7a13b61095af98494dbb090/LICENSE)
- [pyproject.toml](https://github.com/stanfordnlp/dspy/blob/c4e2fbddae79fc6aa7a13b61095af98494dbb090/pyproject.toml)
- [README.md](https://github.com/stanfordnlp/dspy/blob/c4e2fbddae79fc6aa7a13b61095af98494dbb090/README.md)

本类识别 3 条。

## 官方示例线索

- [dspy/primitives/example.py](https://github.com/stanfordnlp/dspy/blob/c4e2fbddae79fc6aa7a13b61095af98494dbb090/dspy/primitives/example.py)
- [tests/examples/test_baleen.py](https://github.com/stanfordnlp/dspy/blob/c4e2fbddae79fc6aa7a13b61095af98494dbb090/tests/examples/test_baleen.py)
- [docs/docs/tutorials/agents/index.ipynb](https://github.com/stanfordnlp/dspy/blob/c4e2fbddae79fc6aa7a13b61095af98494dbb090/docs/docs/tutorials/agents/index.ipynb)
- [docs/docs/tutorials/audio/index.ipynb](https://github.com/stanfordnlp/dspy/blob/c4e2fbddae79fc6aa7a13b61095af98494dbb090/docs/docs/tutorials/audio/index.ipynb)
- [docs/docs/tutorials/classification_finetuning/index.ipynb](https://github.com/stanfordnlp/dspy/blob/c4e2fbddae79fc6aa7a13b61095af98494dbb090/docs/docs/tutorials/classification_finetuning/index.ipynb)
- [docs/docs/tutorials/custom_module/index.ipynb](https://github.com/stanfordnlp/dspy/blob/c4e2fbddae79fc6aa7a13b61095af98494dbb090/docs/docs/tutorials/custom_module/index.ipynb)
- [docs/docs/tutorials/customer_service_agent/index.ipynb](https://github.com/stanfordnlp/dspy/blob/c4e2fbddae79fc6aa7a13b61095af98494dbb090/docs/docs/tutorials/customer_service_agent/index.ipynb)
- [docs/docs/tutorials/entity_extraction/index.ipynb](https://github.com/stanfordnlp/dspy/blob/c4e2fbddae79fc6aa7a13b61095af98494dbb090/docs/docs/tutorials/entity_extraction/index.ipynb)
- [docs/docs/tutorials/games/index.ipynb](https://github.com/stanfordnlp/dspy/blob/c4e2fbddae79fc6aa7a13b61095af98494dbb090/docs/docs/tutorials/games/index.ipynb)
- [docs/docs/tutorials/gepa_aime/index.ipynb](https://github.com/stanfordnlp/dspy/blob/c4e2fbddae79fc6aa7a13b61095af98494dbb090/docs/docs/tutorials/gepa_aime/index.ipynb)
- [docs/docs/tutorials/gepa_facilitysupportanalyzer/index.ipynb](https://github.com/stanfordnlp/dspy/blob/c4e2fbddae79fc6aa7a13b61095af98494dbb090/docs/docs/tutorials/gepa_facilitysupportanalyzer/index.ipynb)
- [docs/docs/tutorials/gepa_papillon/index.ipynb](https://github.com/stanfordnlp/dspy/blob/c4e2fbddae79fc6aa7a13b61095af98494dbb090/docs/docs/tutorials/gepa_papillon/index.ipynb)

本类识别 23 条。

## 测试与持续集成线索

- [tests/__init__.py](https://github.com/stanfordnlp/dspy/blob/c4e2fbddae79fc6aa7a13b61095af98494dbb090/tests/__init__.py)
- [tests/conftest.py](https://github.com/stanfordnlp/dspy/blob/c4e2fbddae79fc6aa7a13b61095af98494dbb090/tests/conftest.py)
- [tests/mock_interpreter.py](https://github.com/stanfordnlp/dspy/blob/c4e2fbddae79fc6aa7a13b61095af98494dbb090/tests/mock_interpreter.py)
- [tests/test_lm15_subtree_updater.py](https://github.com/stanfordnlp/dspy/blob/c4e2fbddae79fc6aa7a13b61095af98494dbb090/tests/test_lm15_subtree_updater.py)
- [tests/test_update_model_metadata.py](https://github.com/stanfordnlp/dspy/blob/c4e2fbddae79fc6aa7a13b61095af98494dbb090/tests/test_update_model_metadata.py)
- [tests/test_vendored_lm15.py](https://github.com/stanfordnlp/dspy/blob/c4e2fbddae79fc6aa7a13b61095af98494dbb090/tests/test_vendored_lm15.py)
- [.github/workflows/benchmark-comment.yml](https://github.com/stanfordnlp/dspy/blob/c4e2fbddae79fc6aa7a13b61095af98494dbb090/.github/workflows/benchmark-comment.yml)
- [.github/workflows/benchmarks.yml](https://github.com/stanfordnlp/dspy/blob/c4e2fbddae79fc6aa7a13b61095af98494dbb090/.github/workflows/benchmarks.yml)
- [.github/workflows/build_and_release.yml](https://github.com/stanfordnlp/dspy/blob/c4e2fbddae79fc6aa7a13b61095af98494dbb090/.github/workflows/build_and_release.yml)
- [.github/workflows/dependency-range.yml](https://github.com/stanfordnlp/dspy/blob/c4e2fbddae79fc6aa7a13b61095af98494dbb090/.github/workflows/dependency-range.yml)
- [.github/workflows/docs-push.yml](https://github.com/stanfordnlp/dspy/blob/c4e2fbddae79fc6aa7a13b61095af98494dbb090/.github/workflows/docs-push.yml)
- [.github/workflows/precommits_check.yml](https://github.com/stanfordnlp/dspy/blob/c4e2fbddae79fc6aa7a13b61095af98494dbb090/.github/workflows/precommits_check.yml)

本类识别 190 条。
