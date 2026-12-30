# P140 mixelpixx/KiCAD-MCP-Server 上游源码入口

固定提交 `5fd371f446c88e487ba356000cd47b2a9d00569c`，本次读取了 677 个实际检出文件。
Python 解析通过 487 个，失败 0 个。使用 Python 3.12.13。
本节是静态检查。执行官方案例、构建扩展和运行上游测试均以对应阶段的实测为准。

## 构建与环境清单

- [package.json](https://github.com/mixelpixx/KiCAD-MCP-Server/blob/5fd371f446c88e487ba356000cd47b2a9d00569c/package.json)
- [pyproject.toml](https://github.com/mixelpixx/KiCAD-MCP-Server/blob/5fd371f446c88e487ba356000cd47b2a9d00569c/pyproject.toml)
- [python/requirements.txt](https://github.com/mixelpixx/KiCAD-MCP-Server/blob/5fd371f446c88e487ba356000cd47b2a9d00569c/python/requirements.txt)
- [requirements.txt](https://github.com/mixelpixx/KiCAD-MCP-Server/blob/5fd371f446c88e487ba356000cd47b2a9d00569c/requirements.txt)

## 上游样例候选

当前检出范围内未发现。

## 上游测试候选

- [python/test_ipc_backend.py](https://github.com/mixelpixx/KiCAD-MCP-Server/blob/5fd371f446c88e487ba356000cd47b2a9d00569c/python/test_ipc_backend.py)
- [tests/__init__.py](https://github.com/mixelpixx/KiCAD-MCP-Server/blob/5fd371f446c88e487ba356000cd47b2a9d00569c/tests/__init__.py)
- [tests/conftest.py](https://github.com/mixelpixx/KiCAD-MCP-Server/blob/5fd371f446c88e487ba356000cd47b2a9d00569c/tests/conftest.py)
- [tests/test_add_board_text_flat_xy.py](https://github.com/mixelpixx/KiCAD-MCP-Server/blob/5fd371f446c88e487ba356000cd47b2a9d00569c/tests/test_add_board_text_flat_xy.py)
- [tests/test_add_board_text_style.py](https://github.com/mixelpixx/KiCAD-MCP-Server/blob/5fd371f446c88e487ba356000cd47b2a9d00569c/tests/test_add_board_text_style.py)
- [tests/test_add_copper_pour.py](https://github.com/mixelpixx/KiCAD-MCP-Server/blob/5fd371f446c88e487ba356000cd47b2a9d00569c/tests/test_add_copper_pour.py)
- [tests/test_add_gnd_stitching_vias.py](https://github.com/mixelpixx/KiCAD-MCP-Server/blob/5fd371f446c88e487ba356000cd47b2a9d00569c/tests/test_add_gnd_stitching_vias.py)
- [tests/test_add_label_empty_schematic.py](https://github.com/mixelpixx/KiCAD-MCP-Server/blob/5fd371f446c88e487ba356000cd47b2a9d00569c/tests/test_add_label_empty_schematic.py)
- [tests/test_add_layer.py](https://github.com/mixelpixx/KiCAD-MCP-Server/blob/5fd371f446c88e487ba356000cd47b2a9d00569c/tests/test_add_layer.py)
- [tests/test_add_library_symbol_property.py](https://github.com/mixelpixx/KiCAD-MCP-Server/blob/5fd371f446c88e487ba356000cd47b2a9d00569c/tests/test_add_library_symbol_property.py)
- [tests/test_add_mounting_hole.py](https://github.com/mixelpixx/KiCAD-MCP-Server/blob/5fd371f446c88e487ba356000cd47b2a9d00569c/tests/test_add_mounting_hole.py)
- [tests/test_add_schematic_component.py](https://github.com/mixelpixx/KiCAD-MCP-Server/blob/5fd371f446c88e487ba356000cd47b2a9d00569c/tests/test_add_schematic_component.py)

## 主要 Python 文件与入口符号

- [download_jlcpcb.py](https://github.com/mixelpixx/KiCAD-MCP-Server/blob/5fd371f446c88e487ba356000cd47b2a9d00569c/download_jlcpcb.py) · `main`
- [python/kicad_interface.py](https://github.com/mixelpixx/KiCAD-MCP-Server/blob/5fd371f446c88e487ba356000cd47b2a9d00569c/python/kicad_interface.py) · `_parse_log_level`、`_parse_positive_int_env`、`_env_flag_enabled`、`_TolerantRotatingFileHandler`、`KiCADInterface`、`_attach_internal_request_id`
- [python/test_ipc_backend.py](https://github.com/mixelpixx/KiCAD-MCP-Server/blob/5fd371f446c88e487ba356000cd47b2a9d00569c/python/test_ipc_backend.py) · `test_connection`、`test_board_access`、`test_board_info`、`test_realtime_track`、`test_realtime_via`、`test_realtime_text`
- [scripts/generate_tool_annotations.py](https://github.com/mixelpixx/KiCAD-MCP-Server/blob/5fd371f446c88e487ba356000cd47b2a9d00569c/scripts/generate_tool_annotations.py) · `ProtoField`、`ProtoMessage`、`fetch_proto_from_gitlab`、`load_proto_from_dir`、`_is_license_comment`、`parse_proto_text`
- [scripts/kicad_sch_reformat.py](https://github.com/mixelpixx/KiCAD-MCP-Server/blob/5fd371f446c88e487ba356000cd47b2a9d00569c/scripts/kicad_sch_reformat.py) · `reformat_text`、`main`
- [gui_driver_plugin/plugins/driver.py](https://github.com/mixelpixx/KiCAD-MCP-Server/blob/5fd371f446c88e487ba356000cd47b2a9d00569c/gui_driver_plugin/plugins/driver.py) · `normalize_label`、`list_frames`、`find_frame`、`_menu_items`、`menu_tree`、`_find_aui_toolbars`
- [gui_driver_plugin/plugins/listener.py](https://github.com/mixelpixx/KiCAD-MCP-Server/blob/5fd371f446c88e487ba356000cd47b2a9d00569c/gui_driver_plugin/plugins/listener.py) · `_token_path`、`_write_token_file`、`wx_executor`、`_checked_png_path`、`_dispatch`、`_token_ok`
- [python/annotations/loader.py](https://github.com/mixelpixx/KiCAD-MCP-Server/blob/5fd371f446c88e487ba356000cd47b2a9d00569c/python/annotations/loader.py) · `_snake_to_pascal`、`_candidate_names`、`AnnotationLoader`
- [python/commands/__init__.py](https://github.com/mixelpixx/KiCAD-MCP-Server/blob/5fd371f446c88e487ba356000cd47b2a9d00569c/python/commands/__init__.py) · `__getattr__`
- [python/commands/_hierplace.py](https://github.com/mixelpixx/KiCAD-MCP-Server/blob/5fd371f446c88e487ba356000cd47b2a9d00569c/python/commands/_hierplace.py) · `Module`、`ModuleGroup`、`group_modules`、`pack`、`hier_place`
- [python/commands/add_library_symbol_property.py](https://github.com/mixelpixx/KiCAD-MCP-Server/blob/5fd371f446c88e487ba356000cd47b2a9d00569c/python/commands/add_library_symbol_property.py) · `_find_symbol_in_lib_symbols`、`_has_property`、`_is_direct_child`、`add_library_symbol_property`
- [python/commands/add_symbol_property.py](https://github.com/mixelpixx/KiCAD-MCP-Server/blob/5fd371f446c88e487ba356000cd47b2a9d00569c/python/commands/add_symbol_property.py) · `_paren_balance`、`_iter_children`、`_iter_bare_atoms`、`_cut_span`、`_strip_hide`、`_find_symbol_in_lib`
