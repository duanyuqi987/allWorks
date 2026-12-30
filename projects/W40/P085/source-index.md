# P085 上游源码索引

课程周次 W40。真实提交为 11f3c7435e71024aa0a2b53710a28d3289d922d1，Git 树有 1961 条文件或子模块记录。

[固定提交](https://github.com/chroma-core/chroma/tree/11f3c7435e71024aa0a2b53710a28d3289d922d1) · [课程阅读要求](../../../inputs/EmbodiedAI_95_Labs_48Weeks/weeks/W40/P085_chroma/SOURCE_MAP.md)

以下入口来自该提交的文件树。调用链、可运行用例与测试结果见各项目验收记录。

## 课程提及路径

- [chromadb/__init__.py](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/chromadb/__init__.py)
- [chromadb/app.py](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/chromadb/app.py)
- [chromadb/base_types.py](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/chromadb/base_types.py)
- [chromadb/chromadb_rust_bindings.pyi](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/chromadb/chromadb_rust_bindings.pyi)
- [chromadb/config.py](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/chromadb/config.py)
- [chromadb/errors.py](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/chromadb/errors.py)
- [chromadb/log_config.yml](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/chromadb/log_config.yml)
- [chromadb/py.typed](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/chromadb/py.typed)
- [chromadb/serde.py](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/chromadb/serde.py)
- [chromadb/types.py](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/chromadb/types.py)
- [idl/makefile](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/idl/makefile)
- [rust/Dockerfile](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/rust/Dockerfile)

本类识别 1004 条。

## 依赖与许可证

- [Cargo.toml](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/Cargo.toml)
- [Dockerfile](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/Dockerfile)
- [LICENSE](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/LICENSE)
- [pyproject.toml](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/pyproject.toml)
- [README.md](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/README.md)
- [requirements.txt](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/requirements.txt)

本类识别 6 条。

## 官方示例线索

- [examples/task_api_example.py](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/examples/task_api_example.py)
- [examples/advanced/forking.ipynb](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/examples/advanced/forking.ipynb)
- [examples/basic_functionality/alternative_embeddings.ipynb](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/examples/basic_functionality/alternative_embeddings.ipynb)
- [examples/basic_functionality/auth.ipynb](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/examples/basic_functionality/auth.ipynb)
- [examples/basic_functionality/in_not_in_filtering.ipynb](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/examples/basic_functionality/in_not_in_filtering.ipynb)
- [examples/basic_functionality/local_persistence.ipynb](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/examples/basic_functionality/local_persistence.ipynb)
- [examples/basic_functionality/start_here.ipynb](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/examples/basic_functionality/start_here.ipynb)
- [examples/basic_functionality/test_get_collection_by_id.ipynb](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/examples/basic_functionality/test_get_collection_by_id.ipynb)
- [examples/basic_functionality/where_filtering.ipynb](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/examples/basic_functionality/where_filtering.ipynb)
- [examples/chat_with_your_documents/load_data.py](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/examples/chat_with_your_documents/load_data.py)
- [examples/chat_with_your_documents/main.py](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/examples/chat_with_your_documents/main.py)
- [examples/gemini/load_data.py](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/examples/gemini/load_data.py)

本类识别 31 条。

## 测试与持续集成线索

- [bin/test.py](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/bin/test.py)
- [.github/workflows/_build_js_bindings.yml](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/.github/workflows/_build_js_bindings.yml)
- [.github/workflows/_build_release_container.yml](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/.github/workflows/_build_release_container.yml)
- [.github/workflows/_build_release_pypi.yml](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/.github/workflows/_build_release_pypi.yml)
- [.github/workflows/_build_release_service_images.yml](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/.github/workflows/_build_release_service_images.yml)
- [.github/workflows/_check_rust_release.yml](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/.github/workflows/_check_rust_release.yml)
- [.github/workflows/_check_spanner_migrations.yml](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/.github/workflows/_check_spanner_migrations.yml)
- [.github/workflows/_deploy.yml](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/.github/workflows/_deploy.yml)
- [.github/workflows/_go-tests.yml](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/.github/workflows/_go-tests.yml)
- [.github/workflows/_javascript-client-tests.yml](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/.github/workflows/_javascript-client-tests.yml)
- [.github/workflows/_python-tests.yml](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/.github/workflows/_python-tests.yml)
- [.github/workflows/_python-vulnerability-scan.yml](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/.github/workflows/_python-vulnerability-scan.yml)

本类识别 265 条。
