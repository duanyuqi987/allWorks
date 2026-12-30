# P107 mani-skill/ManiSkill 上游源码入口

固定提交 `62ff3a5896b4d5b4cf0ac4c8d79afe600c9404a3`，本次读取了 160 个实际检出文件。
Python 解析通过 41 个，失败 0 个。使用 Python 3.12.13。
本节是静态检查。执行官方案例、构建扩展和运行上游测试均以对应阶段的实测为准。

## 构建与环境清单

- [docs/Makefile](https://github.com/mani-skill/ManiSkill/blob/62ff3a5896b4d5b4cf0ac4c8d79afe600c9404a3/docs/Makefile)
- [docs/requirements.txt](https://github.com/mani-skill/ManiSkill/blob/62ff3a5896b4d5b4cf0ac4c8d79afe600c9404a3/docs/requirements.txt)
- [examples/baselines/act/setup.py](https://github.com/mani-skill/ManiSkill/blob/62ff3a5896b4d5b4cf0ac4c8d79afe600c9404a3/examples/baselines/act/setup.py)
- [examples/baselines/bc/setup.py](https://github.com/mani-skill/ManiSkill/blob/62ff3a5896b4d5b4cf0ac4c8d79afe600c9404a3/examples/baselines/bc/setup.py)
- [examples/baselines/diffusion_policy/setup.py](https://github.com/mani-skill/ManiSkill/blob/62ff3a5896b4d5b4cf0ac4c8d79afe600c9404a3/examples/baselines/diffusion_policy/setup.py)
- [mani_skill/assets/robots/panda/realsense2_description/CMakeLists.txt](https://github.com/mani-skill/ManiSkill/blob/62ff3a5896b4d5b4cf0ac4c8d79afe600c9404a3/mani_skill/assets/robots/panda/realsense2_description/CMakeLists.txt)
- [mani_skill/assets/robots/panda/realsense2_description/package.xml](https://github.com/mani-skill/ManiSkill/blob/62ff3a5896b4d5b4cf0ac4c8d79afe600c9404a3/mani_skill/assets/robots/panda/realsense2_description/package.xml)
- [pyproject.toml](https://github.com/mani-skill/ManiSkill/blob/62ff3a5896b4d5b4cf0ac4c8d79afe600c9404a3/pyproject.toml)

## 上游样例候选

- [examples/baselines/act/setup.py](https://github.com/mani-skill/ManiSkill/blob/62ff3a5896b4d5b4cf0ac4c8d79afe600c9404a3/examples/baselines/act/setup.py)
- [examples/baselines/act/train.py](https://github.com/mani-skill/ManiSkill/blob/62ff3a5896b4d5b4cf0ac4c8d79afe600c9404a3/examples/baselines/act/train.py)
- [examples/baselines/act/train_rgbd.py](https://github.com/mani-skill/ManiSkill/blob/62ff3a5896b4d5b4cf0ac4c8d79afe600c9404a3/examples/baselines/act/train_rgbd.py)
- [examples/baselines/bc/bc.py](https://github.com/mani-skill/ManiSkill/blob/62ff3a5896b4d5b4cf0ac4c8d79afe600c9404a3/examples/baselines/bc/bc.py)
- [examples/baselines/bc/bc_rgbd.py](https://github.com/mani-skill/ManiSkill/blob/62ff3a5896b4d5b4cf0ac4c8d79afe600c9404a3/examples/baselines/bc/bc_rgbd.py)
- [examples/baselines/bc/setup.py](https://github.com/mani-skill/ManiSkill/blob/62ff3a5896b4d5b4cf0ac4c8d79afe600c9404a3/examples/baselines/bc/setup.py)
- [examples/baselines/diffusion_policy/setup.py](https://github.com/mani-skill/ManiSkill/blob/62ff3a5896b4d5b4cf0ac4c8d79afe600c9404a3/examples/baselines/diffusion_policy/setup.py)
- [examples/baselines/diffusion_policy/train.py](https://github.com/mani-skill/ManiSkill/blob/62ff3a5896b4d5b4cf0ac4c8d79afe600c9404a3/examples/baselines/diffusion_policy/train.py)
- [examples/baselines/diffusion_policy/train_rgbd.py](https://github.com/mani-skill/ManiSkill/blob/62ff3a5896b4d5b4cf0ac4c8d79afe600c9404a3/examples/baselines/diffusion_policy/train_rgbd.py)
- [examples/baselines/ppo/ppo.py](https://github.com/mani-skill/ManiSkill/blob/62ff3a5896b4d5b4cf0ac4c8d79afe600c9404a3/examples/baselines/ppo/ppo.py)
- [examples/baselines/ppo/ppo_fast.py](https://github.com/mani-skill/ManiSkill/blob/62ff3a5896b4d5b4cf0ac4c8d79afe600c9404a3/examples/baselines/ppo/ppo_fast.py)
- [examples/baselines/ppo/ppo_rgb.py](https://github.com/mani-skill/ManiSkill/blob/62ff3a5896b4d5b4cf0ac4c8d79afe600c9404a3/examples/baselines/ppo/ppo_rgb.py)

## 上游测试候选

- [tests/__init__.py](https://github.com/mani-skill/ManiSkill/blob/62ff3a5896b4d5b4cf0ac4c8d79afe600c9404a3/tests/__init__.py)
- [tests/structs/test_actor.py](https://github.com/mani-skill/ManiSkill/blob/62ff3a5896b4d5b4cf0ac4c8d79afe600c9404a3/tests/structs/test_actor.py)
- [tests/structs/test_link.py](https://github.com/mani-skill/ManiSkill/blob/62ff3a5896b4d5b4cf0ac4c8d79afe600c9404a3/tests/structs/test_link.py)
- [tests/structs/test_obs_mode_struct.py](https://github.com/mani-skill/ManiSkill/blob/62ff3a5896b4d5b4cf0ac4c8d79afe600c9404a3/tests/structs/test_obs_mode_struct.py)
- [tests/structs/test_pose.py](https://github.com/mani-skill/ManiSkill/blob/62ff3a5896b4d5b4cf0ac4c8d79afe600c9404a3/tests/structs/test_pose.py)
- [tests/test_downloads.py](https://github.com/mani-skill/ManiSkill/blob/62ff3a5896b4d5b4cf0ac4c8d79afe600c9404a3/tests/test_downloads.py)
- [tests/test_envs.py](https://github.com/mani-skill/ManiSkill/blob/62ff3a5896b4d5b4cf0ac4c8d79afe600c9404a3/tests/test_envs.py)
- [tests/test_examples.py](https://github.com/mani-skill/ManiSkill/blob/62ff3a5896b4d5b4cf0ac4c8d79afe600c9404a3/tests/test_examples.py)
- [tests/test_gpu_envs.py](https://github.com/mani-skill/ManiSkill/blob/62ff3a5896b4d5b4cf0ac4c8d79afe600c9404a3/tests/test_gpu_envs.py)
- [tests/test_ik_controller.py](https://github.com/mani-skill/ManiSkill/blob/62ff3a5896b4d5b4cf0ac4c8d79afe600c9404a3/tests/test_ik_controller.py)
- [tests/test_replay_trajectory.py](https://github.com/mani-skill/ManiSkill/blob/62ff3a5896b4d5b4cf0ac4c8d79afe600c9404a3/tests/test_replay_trajectory.py)
- [tests/test_sim_state.py](https://github.com/mani-skill/ManiSkill/blob/62ff3a5896b4d5b4cf0ac4c8d79afe600c9404a3/tests/test_sim_state.py)

## 主要 Python 文件与入口符号

- [docs/generate_robot_docs.py](https://github.com/mani-skill/ManiSkill/blob/62ff3a5896b4d5b4cf0ac4c8d79afe600c9404a3/docs/generate_robot_docs.py) · `capture_images`、`main`
- [docs/generate_task_docs.py](https://github.com/mani-skill/ManiSkill/blob/62ff3a5896b4d5b4cf0ac4c8d79afe600c9404a3/docs/generate_task_docs.py) · `main`
- [scripts/data_generation/process_rl_trajectories.py](https://github.com/mani-skill/ManiSkill/blob/62ff3a5896b4d5b4cf0ac4c8d79afe600c9404a3/scripts/data_generation/process_rl_trajectories.py) · `Args`、`main`
- [scripts/mesh/generate_convex_mesh.py](https://github.com/mani-skill/ManiSkill/blob/62ff3a5896b4d5b4cf0ac4c8d79afe600c9404a3/scripts/mesh/generate_convex_mesh.py) · `generate_convex_stl`
