# P139 neka-nat/freecad-mcp 上游源码入口

固定提交 `771b7f10184c67bca6d1b1fad293408f0260dec7`，本次读取了 115 个实际检出文件。
Python 解析通过 99 个，失败 0 个。使用 Python 3.12.13。
本节是静态检查。执行官方案例、构建扩展和运行上游测试均以对应阶段的实测为准。

## 构建与环境清单

- [addon/FreeCADMCP/package.xml](https://github.com/neka-nat/freecad-mcp/blob/771b7f10184c67bca6d1b1fad293408f0260dec7/addon/FreeCADMCP/package.xml)
- [package.xml](https://github.com/neka-nat/freecad-mcp/blob/771b7f10184c67bca6d1b1fad293408f0260dec7/package.xml)
- [pyproject.toml](https://github.com/neka-nat/freecad-mcp/blob/771b7f10184c67bca6d1b1fad293408f0260dec7/pyproject.toml)

## 上游样例候选

- [examples/adk/__init__.py](https://github.com/neka-nat/freecad-mcp/blob/771b7f10184c67bca6d1b1fad293408f0260dec7/examples/adk/__init__.py)
- [examples/adk/agent.py](https://github.com/neka-nat/freecad-mcp/blob/771b7f10184c67bca6d1b1fad293408f0260dec7/examples/adk/agent.py)
- [examples/cantilever_fem.py](https://github.com/neka-nat/freecad-mcp/blob/771b7f10184c67bca6d1b1fad293408f0260dec7/examples/cantilever_fem.py)
- [examples/langchain/react.py](https://github.com/neka-nat/freecad-mcp/blob/771b7f10184c67bca6d1b1fad293408f0260dec7/examples/langchain/react.py)
- [examples/spatial_comments.py](https://github.com/neka-nat/freecad-mcp/blob/771b7f10184c67bca6d1b1fad293408f0260dec7/examples/spatial_comments.py)

## 上游测试候选

- [tests/native/capture_scenario.py](https://github.com/neka-nat/freecad-mcp/blob/771b7f10184c67bca6d1b1fad293408f0260dec7/tests/native/capture_scenario.py)
- [tests/native/fem_scenario.py](https://github.com/neka-nat/freecad-mcp/blob/771b7f10184c67bca6d1b1fad293408f0260dec7/tests/native/fem_scenario.py)
- [tests/native/property_scenario.py](https://github.com/neka-nat/freecad-mcp/blob/771b7f10184c67bca6d1b1fad293408f0260dec7/tests/native/property_scenario.py)
- [tests/native/rollback_scenario.py](https://github.com/neka-nat/freecad-mcp/blob/771b7f10184c67bca6d1b1fad293408f0260dec7/tests/native/rollback_scenario.py)
- [tests/native/spatial_comments_scenario.py](https://github.com/neka-nat/freecad-mcp/blob/771b7f10184c67bca6d1b1fad293408f0260dec7/tests/native/spatial_comments_scenario.py)
- [tests/test_async_status_client.py](https://github.com/neka-nat/freecad-mcp/blob/771b7f10184c67bca6d1b1fad293408f0260dec7/tests/test_async_status_client.py)
- [tests/test_async_status_text.py](https://github.com/neka-nat/freecad-mcp/blob/771b7f10184c67bca6d1b1fad293408f0260dec7/tests/test_async_status_text.py)
- [tests/test_auth.py](https://github.com/neka-nat/freecad-mcp/blob/771b7f10184c67bca6d1b1fad293408f0260dec7/tests/test_auth.py)
- [tests/test_browser_guard.py](https://github.com/neka-nat/freecad-mcp/blob/771b7f10184c67bca6d1b1fad293408f0260dec7/tests/test_browser_guard.py)
- [tests/test_bump_version.py](https://github.com/neka-nat/freecad-mcp/blob/771b7f10184c67bca6d1b1fad293408f0260dec7/tests/test_bump_version.py)
- [tests/test_cli_discovery.py](https://github.com/neka-nat/freecad-mcp/blob/771b7f10184c67bca6d1b1fad293408f0260dec7/tests/test_cli_discovery.py)
- [tests/test_cli_version.py](https://github.com/neka-nat/freecad-mcp/blob/771b7f10184c67bca6d1b1fad293408f0260dec7/tests/test_cli_version.py)

## 主要 Python 文件与入口符号

- [scripts/bump_version.py](https://github.com/neka-nat/freecad-mcp/blob/771b7f10184c67bca6d1b1fad293408f0260dec7/scripts/bump_version.py) · `release_fields`、`read_version`、`check_manifests`、`registry_metadata`、`check_registry`、`atomic_write`
- [addon/FreeCADMCP/InitGui.py](https://github.com/neka-nat/freecad-mcp/blob/771b7f10184c67bca6d1b1fad293408f0260dec7/addon/FreeCADMCP/InitGui.py) · `FreeCADMCPAddonWorkbench`、`_auto_start_mcp`
- [src/freecad_mcp/freecad_client.py](https://github.com/neka-nat/freecad-mcp/blob/771b7f10184c67bca6d1b1fad293408f0260dec7/src/freecad_mcp/freecad_client.py) · `_TimeoutTransport`、`_is_budget`、`FreeCADConnection`
- [src/freecad_mcp/headless.py](https://github.com/neka-nat/freecad-mcp/blob/771b7f10184c67bca6d1b1fad293408f0260dec7/src/freecad_mcp/headless.py) · `HeadlessCancelled`、`_check_cancelled`、`detect_freecadcmd`、`parse_command`、`_split_windows_command`、`_script_dir`
- [src/freecad_mcp/http_transport.py](https://github.com/neka-nat/freecad-mcp/blob/771b7f10184c67bca6d1b1fad293408f0260dec7/src/freecad_mcp/http_transport.py) · `UnsafeListenConfigError`、`parse_listen_host`、`parse_listen_port`、`is_loopback`、`validate_listen_config`、`build_allowed_hosts`
- [src/freecad_mcp/responses.py](https://github.com/neka-nat/freecad-mcp/blob/771b7f10184c67bca6d1b1fad293408f0260dec7/src/freecad_mcp/responses.py) · `ErrorResponse`、`text_response`、`error_response`、`json_response`、`add_screenshot_if_available`
- [src/freecad_mcp/server.py](https://github.com/neka-nat/freecad-mcp/blob/771b7f10184c67bca6d1b1fad293408f0260dec7/src/freecad_mcp/server.py) · `configure_restricted_mode`、`server_lifespan`、`_tool_limiter`、`_run_headless_tool`、`tool`、`get_freecad_connection`
- [src/freecad_mcp/server_state.py](https://github.com/neka-nat/freecad-mcp/blob/771b7f10184c67bca6d1b1fad293408f0260dec7/src/freecad_mcp/server_state.py) · `ServerState`
- [src/freecad_mcp/version.py](https://github.com/neka-nat/freecad-mcp/blob/771b7f10184c67bca6d1b1fad293408f0260dec7/src/freecad_mcp/version.py) · `is_missing_method_fault`、`addon_version_warning`
- [addon/FreeCADMCP/rpc_server/access_policy.py](https://github.com/neka-nat/freecad-mcp/blob/771b7f10184c67bca6d1b1fad293408f0260dec7/addon/FreeCADMCP/rpc_server/access_policy.py) · `denied`、`_number`、`_vector`、`AccessPolicy`
- [addon/FreeCADMCP/rpc_server/commands.py](https://github.com/neka-nat/freecad-mcp/blob/771b7f10184c67bca6d1b1fad293408f0260dec7/addon/FreeCADMCP/rpc_server/commands.py) · `_report_server_command`、`_persist_settings`、`StartRPCServerCommand`、`StopRPCServerCommand`、`ToggleRemoteConnectionsCommand`、`ConfigureAllowedIPsCommand`
- [addon/FreeCADMCP/rpc_server/comment_store.py](https://github.com/neka-nat/freecad-mcp/blob/771b7f10184c67bca6d1b1fad293408f0260dec7/addon/FreeCADMCP/rpc_server/comment_store.py) · `_path`、`sidecar_path_for_doc`、`_read`、`load_comment_store`、`_encoded`、`_publish`
