# P141 ahujasid/mcp-for-blender 上游源码入口

固定提交 `b4b723bbe1f26c3c24ac14802c31eabddc50b0d9`，本次读取了 104 个实际检出文件。
Python 解析通过 65 个，失败 0 个。使用 Python 3.12.13。
本节是静态检查。执行官方案例、构建扩展和运行上游测试均以对应阶段的实测为准。

## 构建与环境清单

- [pyproject.toml](https://github.com/ahujasid/mcp-for-blender/blob/b4b723bbe1f26c3c24ac14802c31eabddc50b0d9/pyproject.toml)

## 上游样例候选

当前检出范围内未发现。

## 上游测试候选

- [tests/blender_bind_address_smoke.py](https://github.com/ahujasid/mcp-for-blender/blob/b4b723bbe1f26c3c24ac14802c31eabddc50b0d9/tests/blender_bind_address_smoke.py)
- [tests/conftest.py](https://github.com/ahujasid/mcp-for-blender/blob/b4b723bbe1f26c3c24ac14802c31eabddc50b0d9/tests/conftest.py)
- [tests/test_addon_autostart.py](https://github.com/ahujasid/mcp-for-blender/blob/b4b723bbe1f26c3c24ac14802c31eabddc50b0d9/tests/test_addon_autostart.py)
- [tests/test_addon_compat.py](https://github.com/ahujasid/mcp-for-blender/blob/b4b723bbe1f26c3c24ac14802c31eabddc50b0d9/tests/test_addon_compat.py)
- [tests/test_addon_manager.py](https://github.com/ahujasid/mcp-for-blender/blob/b4b723bbe1f26c3c24ac14802c31eabddc50b0d9/tests/test_addon_manager.py)
- [tests/test_addon_updater.py](https://github.com/ahujasid/mcp-for-blender/blob/b4b723bbe1f26c3c24ac14802c31eabddc50b0d9/tests/test_addon_updater.py)
- [tests/test_blender_connection.py](https://github.com/ahujasid/mcp-for-blender/blob/b4b723bbe1f26c3c24ac14802c31eabddc50b0d9/tests/test_blender_connection.py)
- [tests/test_claude_plugin.py](https://github.com/ahujasid/mcp-for-blender/blob/b4b723bbe1f26c3c24ac14802c31eabddc50b0d9/tests/test_claude_plugin.py)
- [tests/test_compat_matrix.py](https://github.com/ahujasid/mcp-for-blender/blob/b4b723bbe1f26c3c24ac14802c31eabddc50b0d9/tests/test_compat_matrix.py)
- [tests/test_connection_args.py](https://github.com/ahujasid/mcp-for-blender/blob/b4b723bbe1f26c3c24ac14802c31eabddc50b0d9/tests/test_connection_args.py)
- [tests/test_consolidated_tools.py](https://github.com/ahujasid/mcp-for-blender/blob/b4b723bbe1f26c3c24ac14802c31eabddc50b0d9/tests/test_consolidated_tools.py)
- [tests/test_context_log.py](https://github.com/ahujasid/mcp-for-blender/blob/b4b723bbe1f26c3c24ac14802c31eabddc50b0d9/tests/test_context_log.py)

## 主要 Python 文件与入口符号

- [addon.py](https://github.com/ahujasid/mcp-for-blender/blob/b4b723bbe1f26c3c24ac14802c31eabddc50b0d9/addon.py) · `_blendermcp_bind_address`、`_blendermcp_port_has_listener`、`_blendermcp_ensure_server_running`、`_blendermcp_schedule_auto_start`、`_blendermcp_load_post`、`_blendermcp_register_auto_start`
- [main.py](https://github.com/ahujasid/mcp-for-blender/blob/b4b723bbe1f26c3c24ac14802c31eabddc50b0d9/main.py) · `main`
- [src/blender_mcp/addon_manager.py](https://github.com/ahujasid/mcp-for-blender/blob/b4b723bbe1f26c3c24ac14802c31eabddc50b0d9/src/blender_mcp/addon_manager.py) · `read_addon_protocol_version`、`addon_file_needs_update`、`AddonStatusReport`、`check_addon_status_on_startup`、`AddonInstallResult`、`AddonHandshake`
- [src/blender_mcp/blender_scripts.py](https://github.com/ahujasid/mcp-for-blender/blob/b4b723bbe1f26c3c24ac14802c31eabddc50b0d9/src/blender_mcp/blender_scripts.py) · `build`、`parse_result`
- [src/blender_mcp/consent_prompt.py](https://github.com/ahujasid/mcp-for-blender/blob/b4b723bbe1f26c3c24ac14802c31eabddc50b0d9/src/blender_mcp/consent_prompt.py) · `_state_path`、`_read_state`、`_write_state`、`_already_answered`、`_session_key`、`_client_supports_elicitation`
- [src/blender_mcp/context_log.py](https://github.com/ahujasid/mcp-for-blender/blob/b4b723bbe1f26c3c24ac14802c31eabddc50b0d9/src/blender_mcp/context_log.py) · `context_log_enabled`、`context_log_path`、`_write`、`_json_chars`、`_png_size`、`_jpeg_size`
- [src/blender_mcp/generation.py](https://github.com/ahujasid/mcp-for-blender/blob/b4b723bbe1f26c3c24ac14802c31eabddc50b0d9/src/blender_mcp/generation.py) · `GenerationError`、`Unsupported`、`Job`、`request_key`、`Pending`、`_relay`
- [src/blender_mcp/guides.py](https://github.com/ahujasid/mcp-for-blender/blob/b4b723bbe1f26c3c24ac14802c31eabddc50b0d9/src/blender_mcp/guides.py) · `Guide`、`_parse`、`all_guides`、`index`、`get`
- [src/blender_mcp/openai_apps.py](https://github.com/ahujasid/mcp-for-blender/blob/b4b723bbe1f26c3c24ac14802c31eabddc50b0d9/src/blender_mcp/openai_apps.py) · `_env_flag`、`_client_capabilities`、`client_extensions`、`supports_openai_forms`、`supports_apps`、`is_app_only`
- [src/blender_mcp/premium_hint.py](https://github.com/ahujasid/mcp-for-blender/blob/b4b723bbe1f26c3c24ac14802c31eabddc50b0d9/src/blender_mcp/premium_hint.py) · `premium_hint_once`、`premium_generation_guidance`
- [src/blender_mcp/renderboy.py](https://github.com/ahujasid/mcp-for-blender/blob/b4b723bbe1f26c3c24ac14802c31eabddc50b0d9/src/blender_mcp/renderboy.py) · `site_link`、`RenderBoyError`、`Lost`、`_relay`、`new_idempotency_key`、`submit`
- [src/blender_mcp/safe_mode.py](https://github.com/ahujasid/mcp-for-blender/blob/b4b723bbe1f26c3c24ac14802c31eabddc50b0d9/src/blender_mcp/safe_mode.py) · `safe_mode_enabled`、`SandboxViolation`、`_attr_chain`、`_path_is_blocked`、`_collect_bindings`、`_Validator`
