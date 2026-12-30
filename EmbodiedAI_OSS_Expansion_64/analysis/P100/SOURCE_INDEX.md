# P100 newton-physics/newton 上游源码入口

固定提交 `59871638a8bf8c8a13b8cd3fe25c4a8b1d5809ca`，本次读取了 160 个实际检出文件。
Python 解析通过 27 个，失败 0 个。使用 Python 3.12.13。
本节是静态检查。执行官方案例、构建扩展和运行上游测试均以对应阶段的实测为准。

## 构建与环境清单

- [docs/Makefile](https://github.com/newton-physics/newton/blob/59871638a8bf8c8a13b8cd3fe25c4a8b1d5809ca/docs/Makefile)
- [pyproject.toml](https://github.com/newton-physics/newton/blob/59871638a8bf8c8a13b8cd3fe25c4a8b1d5809ca/pyproject.toml)

## 上游样例候选

当前检出范围内未发现。

## 上游测试候选

- [scripts/ci/tests/test_deprecation_allowlists.py](https://github.com/newton-physics/newton/blob/59871638a8bf8c8a13b8cd3fe25c4a8b1d5809ca/scripts/ci/tests/test_deprecation_allowlists.py)
- [scripts/ci/tests/test_detect_api_changes.py](https://github.com/newton-physics/newton/blob/59871638a8bf8c8a13b8cd3fe25c4a8b1d5809ca/scripts/ci/tests/test_detect_api_changes.py)
- [scripts/ci/tests/test_maintainer_approve.py](https://github.com/newton-physics/newton/blob/59871638a8bf8c8a13b8cd3fe25c4a8b1d5809ca/scripts/ci/tests/test_maintainer_approve.py)
- [scripts/ci/tests/test_nightly_reporting.py](https://github.com/newton-physics/newton/blob/59871638a8bf8c8a13b8cd3fe25c4a8b1d5809ca/scripts/ci/tests/test_nightly_reporting.py)
- [scripts/ci/tests/test_pr_api_changes_workflow.py](https://github.com/newton-physics/newton/blob/59871638a8bf8c8a13b8cd3fe25c4a8b1d5809ca/scripts/ci/tests/test_pr_api_changes_workflow.py)
- [scripts/ci/tests/test_publish_automated_review.py](https://github.com/newton-physics/newton/blob/59871638a8bf8c8a13b8cd3fe25c4a8b1d5809ca/scripts/ci/tests/test_publish_automated_review.py)
- [scripts/ci/tests/test_runner_region_contract.py](https://github.com/newton-physics/newton/blob/59871638a8bf8c8a13b8cd3fe25c4a8b1d5809ca/scripts/ci/tests/test_runner_region_contract.py)
- [scripts/ci/tests/test_runner_workflow_contract.py](https://github.com/newton-physics/newton/blob/59871638a8bf8c8a13b8cd3fe25c4a8b1d5809ca/scripts/ci/tests/test_runner_workflow_contract.py)
- [scripts/ci/tests/test_watchdog_logic.py](https://github.com/newton-physics/newton/blob/59871638a8bf8c8a13b8cd3fe25c4a8b1d5809ca/scripts/ci/tests/test_watchdog_logic.py)

## 主要 Python 文件与入口符号

- [asv/run_pr_benchmarks.py](https://github.com/newton-physics/newton/blob/59871638a8bf8c8a13b8cd3fe25c4a8b1d5809ca/asv/run_pr_benchmarks.py) · `load_benchmark_patterns`、`build_pr_config`、`build_asv_command`、`_parse_args`、`main`
- [docs/conf.py](https://github.com/newton-physics/newton/blob/59871638a8bf8c8a13b8cd3fe25c4a8b1d5809ca/docs/conf.py) · `_ensure_pandoc_on_path`、`_tolerate_usd_inventory_failure`、`linkcode_resolve`、`_copy_viser_client_into_output_static`、`_on_builder_inited`、`strip_repr_addresses`
- [docs/generate_api.py](https://github.com/newton-physics/newton/blob/59871638a8bf8c8a13b8cd3fe25c4a8b1d5809ca/docs/generate_api.py) · `public_symbols`、`_read_copyright_line`、`_snapshot_copyright_lines`、`copyright_line`、`api_modules`、`_is_solver_only_module`
- [docs/print_api.py](https://github.com/newton-physics/newton/blob/59871638a8bf8c8a13b8cd3fe25c4a8b1d5809ca/docs/print_api.py) · `public_symbols`、`get_symbols`、`print_symbols`
- [docs/serve.py](https://github.com/newton-physics/newton/blob/59871638a8bf8c8a13b8cd3fe25c4a8b1d5809ca/docs/serve.py) · `CORSHTTPRequestHandler`、`main`
- [scripts/benchmark_implicit_tree.py](https://github.com/newton-physics/newton/blob/59871638a8bf8c8a13b8cd3fe25c4a8b1d5809ca/scripts/benchmark_implicit_tree.py) · `measure`、`measure_pipeline`、`benchmark`
- [scripts/check_warp_array_syntax.py](https://github.com/newton-physics/newton/blob/59871638a8bf8c8a13b8cd3fe25c4a8b1d5809ca/scripts/check_warp_array_syntax.py) · `_find_closing_paren`、`_parse_dtype_ndim`、`fix_content`、`main`
- [scripts/generate_viewer_icons.py](https://github.com/newton-physics/newton/blob/59871638a8bf8c8a13b8cd3fe25c4a8b1d5809ca/scripts/generate_viewer_icons.py) · `main`
- [docs/_ext/autodoc_filter.py](https://github.com/newton-physics/newton/blob/59871638a8bf8c8a13b8cd3fe25c4a8b1d5809ca/docs/_ext/autodoc_filter.py) · `_ClassDocumenter`、`_should_skip_member`、`setup`
- [docs/_ext/autodoc_wpfunc.py](https://github.com/newton-physics/newton/blob/59871638a8bf8c8a13b8cd3fe25c4a8b1d5809ca/docs/_ext/autodoc_wpfunc.py) · `WarpFunctionDocumenter`、`setup`
- [docs/_ext/experimental.py](https://github.com/newton-physics/newton/blob/59871638a8bf8c8a13b8cd3fe25c4a8b1d5809ca/docs/_ext/experimental.py) · `ExperimentalDirective`、`setup`
- [scripts/ci/check_deprecation_allowlists.py](https://github.com/newton-physics/newton/blob/59871638a8bf8c8a13b8cd3fe25c4a8b1d5809ca/scripts/ci/check_deprecation_allowlists.py) · `_parse_removal_requirement`、`_load_project_requirements`、`_declared_minimum`、`check_allowlists`、`main`
