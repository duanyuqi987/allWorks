# P109 robocasa/robocasa 上游源码入口

固定提交 `8471065f52d088a0070d310c0d6ed599d099089e`，本次读取了 160 个实际检出文件。
Python 解析通过 96 个，失败 0 个。使用 Python 3.12.13。
本节是静态检查。执行官方案例、构建扩展和运行上游测试均以对应阶段的实测为准。

## 构建与环境清单

- [docs/Makefile](https://github.com/robocasa/robocasa/blob/8471065f52d088a0070d310c0d6ed599d099089e/docs/Makefile)
- [docs/_versions/v0.2/Makefile](https://github.com/robocasa/robocasa/blob/8471065f52d088a0070d310c0d6ed599d099089e/docs/_versions/v0.2/Makefile)
- [requirements.txt](https://github.com/robocasa/robocasa/blob/8471065f52d088a0070d310c0d6ed599d099089e/requirements.txt)
- [setup.py](https://github.com/robocasa/robocasa/blob/8471065f52d088a0070d310c0d6ed599d099089e/setup.py)

## 上游样例候选

- [robocasa/demos/__init__.py](https://github.com/robocasa/robocasa/blob/8471065f52d088a0070d310c0d6ed599d099089e/robocasa/demos/__init__.py)
- [robocasa/demos/demo_kitchen_scenes.py](https://github.com/robocasa/robocasa/blob/8471065f52d088a0070d310c0d6ed599d099089e/robocasa/demos/demo_kitchen_scenes.py)
- [robocasa/demos/demo_objects.py](https://github.com/robocasa/robocasa/blob/8471065f52d088a0070d310c0d6ed599d099089e/robocasa/demos/demo_objects.py)
- [robocasa/demos/demo_tasks.py](https://github.com/robocasa/robocasa/blob/8471065f52d088a0070d310c0d6ed599d099089e/robocasa/demos/demo_tasks.py)
- [robocasa/demos/demo_teleop.py](https://github.com/robocasa/robocasa/blob/8471065f52d088a0070d310c0d6ed599d099089e/robocasa/demos/demo_teleop.py)

## 上游测试候选

- [robocasa/scripts/asset_scripts/test_objects.py](https://github.com/robocasa/robocasa/blob/8471065f52d088a0070d310c0d6ed599d099089e/robocasa/scripts/asset_scripts/test_objects.py)
- [tests/test_asset_load_speed.py](https://github.com/robocasa/robocasa/blob/8471065f52d088a0070d310c0d6ed599d099089e/tests/test_asset_load_speed.py)
- [tests/test_dataset_playback.py](https://github.com/robocasa/robocasa/blob/8471065f52d088a0070d310c0d6ed599d099089e/tests/test_dataset_playback.py)
- [tests/test_datasets.py](https://github.com/robocasa/robocasa/blob/8471065f52d088a0070d310c0d6ed599d099089e/tests/test_datasets.py)
- [tests/test_door_fixtures.py](https://github.com/robocasa/robocasa/blob/8471065f52d088a0070d310c0d6ed599d099089e/tests/test_door_fixtures.py)
- [tests/test_env_determinism.py](https://github.com/robocasa/robocasa/blob/8471065f52d088a0070d310c0d6ed599d099089e/tests/test_env_determinism.py)
- [tests/test_env_speed.py](https://github.com/robocasa/robocasa/blob/8471065f52d088a0070d310c0d6ed599d099089e/tests/test_env_speed.py)
- [tests/test_fixtures.py](https://github.com/robocasa/robocasa/blob/8471065f52d088a0070d310c0d6ed599d099089e/tests/test_fixtures.py)
- [tests/test_layouts.py](https://github.com/robocasa/robocasa/blob/8471065f52d088a0070d310c0d6ed599d099089e/tests/test_layouts.py)
- [tests/test_novel_instruction.py](https://github.com/robocasa/robocasa/blob/8471065f52d088a0070d310c0d6ed599d099089e/tests/test_novel_instruction.py)
- [tests/test_tasks_validity.py](https://github.com/robocasa/robocasa/blob/8471065f52d088a0070d310c0d6ed599d099089e/tests/test_tasks_validity.py)

## 主要 Python 文件与入口符号

- [docs/conf.py](https://github.com/robocasa/robocasa/blob/8471065f52d088a0070d310c0d6ed599d099089e/docs/conf.py) · `_rc_anchor_id_from_activity_title`、`_rc_escape_html`、`_rc_format_desc_html`、`_generate_composite_tasks_details`、`_has_module`
- [docs/postprocess_sphinx_static.py](https://github.com/robocasa/robocasa/blob/8471065f52d088a0070d310c0d6ed599d099089e/docs/postprocess_sphinx_static.py) · `_copytree_overwrite`、`_rewrite_html_static_refs`、`main`
- [robocasa/scripts/bench_speed.py](https://github.com/robocasa/robocasa/blob/8471065f52d088a0070d310c0d6ed599d099089e/robocasa/scripts/bench_speed.py) · `run_rollout`、`log_info`、`run_bench`、`get_args`
- [robocasa/scripts/browse_mjcf_model.py](https://github.com/robocasa/robocasa/blob/8471065f52d088a0070d310c0d6ed599d099089e/robocasa/scripts/browse_mjcf_model.py) · `edit_model_xml`、`read_model`、`get_model_screenshot`、`render_model`、`view_mjcf`
- [robocasa/scripts/build_fixture_style_groups.py](https://github.com/robocasa/robocasa/blob/8471065f52d088a0070d310c0d6ed599d099089e/robocasa/scripts/build_fixture_style_groups.py) · `FixtureSpec`、`_find_repo_root`、`_read_text`、`_strip_inline_comment`、`_parse_style_yaml_fixture`、`_parse_fixture_registry_keys`
- [robocasa/scripts/collect_demos.py](https://github.com/robocasa/robocasa/blob/8471065f52d088a0070d310c0d6ed599d099089e/robocasa/scripts/collect_demos.py) · `is_empty_input_spacemouse`、`collect_human_trajectory`、`gather_demonstrations_as_hdf5`
- [robocasa/scripts/download_datasets.py](https://github.com/robocasa/robocasa/blob/8471065f52d088a0070d310c0d6ed599d099089e/robocasa/scripts/download_datasets.py) · `_get_direct_download_url`、`DownloadProgressBar`、`download_url`、`download_datasets`、`download_and_extract_from_box`
- [robocasa/scripts/download_kitchen_assets.py](https://github.com/robocasa/robocasa/blob/8471065f52d088a0070d310c0d6ed599d099089e/robocasa/scripts/download_kitchen_assets.py) · `_get_direct_download_url`、`DownloadProgressBar`、`url_is_alive`、`download_url`、`download_and_extract_zip`、`download_kitchen_assets`
- [robocasa/utils/camera_utils.py](https://github.com/robocasa/robocasa/blob/8471065f52d088a0070d310c0d6ed599d099089e/robocasa/utils/camera_utils.py) · `euler_to_calc_quat`、`deep_update`、`get_robot_cam_configs`、`set_cameras`、`randomize_cameras`
- [robocasa/utils/config_utils.py](https://github.com/robocasa/robocasa/blob/8471065f52d088a0070d310c0d6ed599d099089e/robocasa/utils/config_utils.py) · `is_stale_controller_config`、`refactor_composite_controller_config`
- [robocasa/utils/dataset_registry_utils.py](https://github.com/robocasa/robocasa/blob/8471065f52d088a0070d310c0d6ed599d099089e/robocasa/utils/dataset_registry_utils.py) · `get_ds_meta`、`get_ds_path`、`get_ds_soup`、`add_cotraining_weights`、`get_task_horizon`
- [robocasa/utils/env_utils.py](https://github.com/robocasa/robocasa/blob/8471065f52d088a0070d310c0d6ed599d099089e/robocasa/utils/env_utils.py) · `create_env`、`convert_action`、`run_random_rollouts`、`determine_face_dir`、`get_current_layout_stool_rotations`、`categorize_stool_rotations`
