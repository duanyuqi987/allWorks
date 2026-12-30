# P150 Nate711/pupperv3-monorepo 上游源码入口

固定提交 `6f96c5e79faa05492992c19918f8cd90b9243281`，本次读取了 160 个实际检出文件。
Python 解析通过 15 个，失败 1 个。使用 Python 3.12.13。
本节是静态检查。执行官方案例、构建扩展和运行上游测试均以对应阶段的实测为准。

## 构建与环境清单

- [ai/llm-ui/agent-starter-python/pyproject.toml](https://github.com/Nate711/pupperv3-monorepo/blob/6f96c5e79faa05492992c19918f8cd90b9243281/ai/llm-ui/agent-starter-python/pyproject.toml)
- [ai/llm-ui/live-audio-original/package.json](https://github.com/Nate711/pupperv3-monorepo/blob/6f96c5e79faa05492992c19918f8cd90b9243281/ai/llm-ui/live-audio-original/package.json)
- [ai/llm-ui/live-audio/package.json](https://github.com/Nate711/pupperv3-monorepo/blob/6f96c5e79faa05492992c19918f8cd90b9243281/ai/llm-ui/live-audio/package.json)
- [ai/llm-ui/live-audio/pyproject.toml](https://github.com/Nate711/pupperv3-monorepo/blob/6f96c5e79faa05492992c19918f8cd90b9243281/ai/llm-ui/live-audio/pyproject.toml)
- [ai/llm-ui/moonshine-test/pyproject.toml](https://github.com/Nate711/pupperv3-monorepo/blob/6f96c5e79faa05492992c19918f8cd90b9243281/ai/llm-ui/moonshine-test/pyproject.toml)
- [ai/llm-ui/ui-rs/Cargo.toml](https://github.com/Nate711/pupperv3-monorepo/blob/6f96c5e79faa05492992c19918f8cd90b9243281/ai/llm-ui/ui-rs/Cargo.toml)
- [ai/playground/image-description-benchmark/pyproject.toml](https://github.com/Nate711/pupperv3-monorepo/blob/6f96c5e79faa05492992c19918f8cd90b9243281/ai/playground/image-description-benchmark/pyproject.toml)
- [ai/playground/livekit-tracing/pyproject.toml](https://github.com/Nate711/pupperv3-monorepo/blob/6f96c5e79faa05492992c19918f8cd90b9243281/ai/playground/livekit-tracing/pyproject.toml)
- [ai/playground/test_project/pyproject.toml](https://github.com/Nate711/pupperv3-monorepo/blob/6f96c5e79faa05492992c19918f8cd90b9243281/ai/playground/test_project/pyproject.toml)
- [ai/playground/undistory/pyproject.toml](https://github.com/Nate711/pupperv3-monorepo/blob/6f96c5e79faa05492992c19918f8cd90b9243281/ai/playground/undistory/pyproject.toml)
- [ai/playground/vlm-nav/pyproject.toml](https://github.com/Nate711/pupperv3-monorepo/blob/6f96c5e79faa05492992c19918f8cd90b9243281/ai/playground/vlm-nav/pyproject.toml)
- [ai/rl/pyproject.toml](https://github.com/Nate711/pupperv3-monorepo/blob/6f96c5e79faa05492992c19918f8cd90b9243281/ai/rl/pyproject.toml)
- [ai/rl/requirements.txt](https://github.com/Nate711/pupperv3-monorepo/blob/6f96c5e79faa05492992c19918f8cd90b9243281/ai/rl/requirements.txt)
- [pupper-rs/Cargo.toml](https://github.com/Nate711/pupperv3-monorepo/blob/6f96c5e79faa05492992c19918f8cd90b9243281/pupper-rs/Cargo.toml)

## 上游样例候选

当前检出范围内未发现。

## 上游测试候选

- [ai/llm-ui/live-audio/test_queue.py](https://github.com/Nate711/pupperv3-monorepo/blob/6f96c5e79faa05492992c19918f8cd90b9243281/ai/llm-ui/live-audio/test_queue.py)
- [ai/rl/test_config.py](https://github.com/Nate711/pupperv3-monorepo/blob/6f96c5e79faa05492992c19918f8cd90b9243281/ai/rl/test_config.py)
- [ros2_ws/test_animation_system.py](https://github.com/Nate711/pupperv3-monorepo/blob/6f96c5e79faa05492992c19918f8cd90b9243281/ros2_ws/test_animation_system.py)

## 主要 Python 文件与入口符号

- [analysis/histogram.py](https://github.com/Nate711/pupperv3-monorepo/blob/6f96c5e79faa05492992c19918f8cd90b9243281/analysis/histogram.py) · `main`、`plot_histograms`
- [ros2_ws/test_animation_system.py](https://github.com/Nate711/pupperv3-monorepo/blob/6f96c5e79faa05492992c19918f8cd90b9243281/ros2_ws/test_animation_system.py) · `AnimationTester`、`main`
- [scripts/mcap_to_csv.py](https://github.com/Nate711/pupperv3-monorepo/blob/6f96c5e79faa05492992c19918f8cd90b9243281/scripts/mcap_to_csv.py) · `read_joint_states`、`filter_by_time_range`、`subsample_messages`、`write_joint_states_csv`、`main`
- [ai/rl/main.py](https://github.com/Nate711/pupperv3-monorepo/blob/6f96c5e79faa05492992c19918f8cd90b9243281/ai/rl/main.py) · `main`
- [ai/rl/pupper_mjx_rl_training.py](https://github.com/Nate711/pupperv3-monorepo/blob/6f96c5e79faa05492992c19918f8cd90b9243281/ai/rl/pupper_mjx_rl_training.py) · `SystemChecker`、`ModelManager`、`Trainer`、`main`
- [ai/rl/test_config.py](https://github.com/Nate711/pupperv3-monorepo/blob/6f96c5e79faa05492992c19918f8cd90b9243281/ai/rl/test_config.py) · `test_config`
- [robot/utils/check_batt_voltage.py](https://github.com/Nate711/pupperv3-monorepo/blob/6f96c5e79faa05492992c19918f8cd90b9243281/robot/utils/check_batt_voltage.py) · `read_from_i2c`、`get_battery_voltage`、`broadcast_message`、`main`
- [scripts/animation_editor/main.py](https://github.com/Nate711/pupperv3-monorepo/blob/6f96c5e79faa05492992c19918f8cd90b9243281/scripts/animation_editor/main.py) · `plot_csv_timeseries`、`main`
- [scripts/mcap_tools/extract_images_from_mcap_simple.py](https://github.com/Nate711/pupperv3-monorepo/blob/6f96c5e79faa05492992c19918f8cd90b9243281/scripts/mcap_tools/extract_images_from_mcap_simple.py) · `extract_compressed_images`、`main`
- [scripts/mcap_tools/main.py](https://github.com/Nate711/pupperv3-monorepo/blob/6f96c5e79faa05492992c19918f8cd90b9243281/scripts/mcap_tools/main.py) · `main`
- [ai/llm-ui/live-audio/robot_server.py](https://github.com/Nate711/pupperv3-monorepo/blob/6f96c5e79faa05492992c19918f8cd90b9243281/ai/llm-ui/live-audio/robot_server.py) · `RobotState`、`add_request_id`、`handle_client`、`process_command_queue`、`handle_command`、`main`
- [ai/llm-ui/live-audio/test_queue.py](https://github.com/Nate711/pupperv3-monorepo/blob/6f96c5e79faa05492992c19918f8cd90b9243281/ai/llm-ui/live-audio/test_queue.py) · `test_command_queue`

## 解析失败

- `ai/rl/pupper_mjx_rl_use_this.py:28 invalid syntax`
