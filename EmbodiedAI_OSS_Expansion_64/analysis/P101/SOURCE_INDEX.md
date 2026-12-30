# P101 isaac-sim/IsaacSim 上游源码入口

固定提交 `ad7eb074b8a3e46ba52ab48dd655369119a9d12c`，本次读取了 160 个实际检出文件。
Python 解析通过 51 个，失败 0 个。使用 Python 3.12.13。
本节是静态检查。执行官方案例、构建扩展和运行上游测试均以对应阶段的实测为准。

## 构建与环境清单

- [source/extensions/isaacsim.asset.importer.urdf/data/urdf/robots/franka_description/package.xml](https://github.com/isaac-sim/IsaacSim/blob/ad7eb074b8a3e46ba52ab48dd655369119a9d12c/source/extensions/isaacsim.asset.importer.urdf/data/urdf/robots/franka_description/package.xml)
- [source/extensions/isaacsim.asset.transformer.rules/pyproject.toml](https://github.com/isaac-sim/IsaacSim/blob/ad7eb074b8a3e46ba52ab48dd655369119a9d12c/source/extensions/isaacsim.asset.transformer.rules/pyproject.toml)
- [source/extensions/isaacsim.ros2.control/library/backend/package.xml](https://github.com/isaac-sim/IsaacSim/blob/ad7eb074b8a3e46ba52ab48dd655369119a9d12c/source/extensions/isaacsim.ros2.control/library/backend/package.xml)
- [source/tools/zmq_bridge/requirements.txt](https://github.com/isaac-sim/IsaacSim/blob/ad7eb074b8a3e46ba52ab48dd655369119a9d12c/source/tools/zmq_bridge/requirements.txt)

## 上游样例候选

当前检出范围内未发现。

## 上游测试候选

当前检出范围内未发现。

## 主要 Python 文件与入口符号

- [source/scripts/run_tests.py](https://github.com/isaac-sim/IsaacSim/blob/ad7eb074b8a3e46ba52ab48dd655369119a9d12c/source/scripts/run_tests.py) · `load_config`、`match_patterns`、`discover_scripts`、`categorize_and_bucket`、`has_failure_keywords`、`run_scripts`
- [source/python_packages/isaacsim/__init__.py](https://github.com/isaac-sim/IsaacSim/blob/ad7eb074b8a3e46ba52ab48dd655369119a9d12c/source/python_packages/isaacsim/__init__.py) · `aarch_preload_checking`、`bootstrap_kernel`、`expose_api`、`main`、`exception_handler`
- [source/python_packages/isaacsim/__main__.py](https://github.com/isaac-sim/IsaacSim/blob/ad7eb074b8a3e46ba52ab48dd655369119a9d12c/source/python_packages/isaacsim/__main__.py) · `generate_vscode_settings`
- [source/standalone_examples/benchmarks/benchmark_articulation_actuator_graphs.py](https://github.com/isaac-sim/IsaacSim/blob/ad7eb074b8a3e46ba52ab48dd655369119a9d12c/source/standalone_examples/benchmarks/benchmark_articulation_actuator_graphs.py) · `parse_args`、`summarize`、`setup_stage`、`build_wrapper`、`graph_mode`、`measure_us`
- [source/standalone_examples/benchmarks/benchmark_articulation_actuator_grouping.py](https://github.com/isaac-sim/IsaacSim/blob/ad7eb074b8a3e46ba52ab48dd655369119a9d12c/source/standalone_examples/benchmarks/benchmark_articulation_actuator_grouping.py) · `setup_stage`、`author_usd_actuators`、`build_baseline_configs`、`build_grouped_config`、`synchronize`、`summarize`
- [source/standalone_examples/benchmarks/benchmark_camera.py](https://github.com/isaac-sim/IsaacSim/blob/ad7eb074b8a3e46ba52ab48dd655369119a9d12c/source/standalone_examples/benchmarks/benchmark_camera.py) · `collect_validation`
- [source/standalone_examples/benchmarks/benchmark_core_world.py](https://github.com/isaac-sim/IsaacSim/blob/ad7eb074b8a3e46ba52ab48dd655369119a9d12c/source/standalone_examples/benchmarks/benchmark_core_world.py) · `define_environment`、`clone_environments`、`create_cube_views`、`create_articulation_views`
- [source/standalone_examples/benchmarks/benchmark_mobility_gen_recording.py](https://github.com/isaac-sim/IsaacSim/blob/ad7eb074b8a3e46ba52ab48dd655369119a9d12c/source/standalone_examples/benchmarks/benchmark_mobility_gen_recording.py) · `MobilityGenRecorder`、`_ms`、`collect_validation`
- [source/standalone_examples/benchmarks/benchmark_physx_lidar.py](https://github.com/isaac-sim/IsaacSim/blob/ad7eb074b8a3e46ba52ab48dd655369119a9d12c/source/standalone_examples/benchmarks/benchmark_physx_lidar.py) · `_build_lidar_rays`、`collect_validation`
- [source/standalone_examples/benchmarks/benchmark_robot_motion_cumotion_rmpflow.py](https://github.com/isaac-sim/IsaacSim/blob/ad7eb074b8a3e46ba52ab48dd655369119a9d12c/source/standalone_examples/benchmarks/benchmark_robot_motion_cumotion_rmpflow.py) · `_PhysicsStepTimingRecorder`、`_make_physics_pre_step`、`_store_physics_step_timing_custom_measurements`、`start_commands`、`collect_validation`
- [source/standalone_examples/benchmarks/benchmark_robot_motion_lula_rmpflow.py](https://github.com/isaac-sim/IsaacSim/blob/ad7eb074b8a3e46ba52ab48dd655369119a9d12c/source/standalone_examples/benchmarks/benchmark_robot_motion_lula_rmpflow.py) · `_load_franka_rmpflow_world`、`_PhysicsStepTimingRecorder`、`_make_physics_pre_step`、`_store_physics_step_timing_custom_measurements`、`start_commands`、`collect_validation`
- [source/standalone_examples/benchmarks/benchmark_robots_evobot.py](https://github.com/isaac-sim/IsaacSim/blob/ad7eb074b8a3e46ba52ab48dd655369119a9d12c/source/standalone_examples/benchmarks/benchmark_robots_evobot.py) · `start_commands`、`collect_validation`
