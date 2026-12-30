# P024 上游源码索引

课程周次 W16。真实提交为 663605c5e1ac1a2cf1b6c05e331ac262e41718fb，Git 树有 437 条文件或子模块记录。

[固定提交](https://github.com/robfiras/loco-mujoco/tree/663605c5e1ac1a2cf1b6c05e331ac262e41718fb) · [课程阅读要求](../../../inputs/EmbodiedAI_95_Labs_48Weeks/weeks/W16/P024_loco-mujoco/SOURCE_MAP.md)

以下入口来自该提交的文件树。调用链、可运行用例与测试结果见各项目验收记录。

## 课程提及路径

- [loco_mujoco/__init__.py](https://github.com/robfiras/loco-mujoco/blob/663605c5e1ac1a2cf1b6c05e331ac262e41718fb/loco_mujoco/__init__.py)
- [loco_mujoco/algorithms/__init__.py](https://github.com/robfiras/loco-mujoco/blob/663605c5e1ac1a2cf1b6c05e331ac262e41718fb/loco_mujoco/algorithms/__init__.py)
- [loco_mujoco/algorithms/amp_jax.py](https://github.com/robfiras/loco-mujoco/blob/663605c5e1ac1a2cf1b6c05e331ac262e41718fb/loco_mujoco/algorithms/amp_jax.py)
- [loco_mujoco/algorithms/gail_jax.py](https://github.com/robfiras/loco-mujoco/blob/663605c5e1ac1a2cf1b6c05e331ac262e41718fb/loco_mujoco/algorithms/gail_jax.py)
- [loco_mujoco/algorithms/ppo_jax.py](https://github.com/robfiras/loco-mujoco/blob/663605c5e1ac1a2cf1b6c05e331ac262e41718fb/loco_mujoco/algorithms/ppo_jax.py)
- [loco_mujoco/algorithms/supermimic_jax.py](https://github.com/robfiras/loco-mujoco/blob/663605c5e1ac1a2cf1b6c05e331ac262e41718fb/loco_mujoco/algorithms/supermimic_jax.py)
- [loco_mujoco/core/__init__.py](https://github.com/robfiras/loco-mujoco/blob/663605c5e1ac1a2cf1b6c05e331ac262e41718fb/loco_mujoco/core/__init__.py)
- [loco_mujoco/core/mujoco_base.py](https://github.com/robfiras/loco-mujoco/blob/663605c5e1ac1a2cf1b6c05e331ac262e41718fb/loco_mujoco/core/mujoco_base.py)
- [loco_mujoco/core/mujoco_mjx.py](https://github.com/robfiras/loco-mujoco/blob/663605c5e1ac1a2cf1b6c05e331ac262e41718fb/loco_mujoco/core/mujoco_mjx.py)
- [loco_mujoco/core/README.md](https://github.com/robfiras/loco-mujoco/blob/663605c5e1ac1a2cf1b6c05e331ac262e41718fb/loco_mujoco/core/README.md)
- [loco_mujoco/core/stateful_object.py](https://github.com/robfiras/loco-mujoco/blob/663605c5e1ac1a2cf1b6c05e331ac262e41718fb/loco_mujoco/core/stateful_object.py)
- [loco_mujoco/environments/__init__.py](https://github.com/robfiras/loco-mujoco/blob/663605c5e1ac1a2cf1b6c05e331ac262e41718fb/loco_mujoco/environments/__init__.py)

本类识别 153 条。

## 依赖与许可证

- [LICENSE](https://github.com/robfiras/loco-mujoco/blob/663605c5e1ac1a2cf1b6c05e331ac262e41718fb/LICENSE)
- [Makefile](https://github.com/robfiras/loco-mujoco/blob/663605c5e1ac1a2cf1b6c05e331ac262e41718fb/Makefile)
- [pyproject.toml](https://github.com/robfiras/loco-mujoco/blob/663605c5e1ac1a2cf1b6c05e331ac262e41718fb/pyproject.toml)
- [README.md](https://github.com/robfiras/loco-mujoco/blob/663605c5e1ac1a2cf1b6c05e331ac262e41718fb/README.md)
- [setup.py](https://github.com/robfiras/loco-mujoco/blob/663605c5e1ac1a2cf1b6c05e331ac262e41718fb/setup.py)

本类识别 5 条。

## 官方示例线索

- [examples/speed_test.py](https://github.com/robfiras/loco-mujoco/blob/663605c5e1ac1a2cf1b6c05e331ac262e41718fb/examples/speed_test.py)
- [examples/replay_datasets/example.py](https://github.com/robfiras/loco-mujoco/blob/663605c5e1ac1a2cf1b6c05e331ac262e41718fb/examples/replay_datasets/example.py)
- [examples/replay_datasets/smpl_example.py](https://github.com/robfiras/loco-mujoco/blob/663605c5e1ac1a2cf1b6c05e331ac262e41718fb/examples/replay_datasets/smpl_example.py)
- [examples/trajectory_generation/standing_humanoid.py](https://github.com/robfiras/loco-mujoco/blob/663605c5e1ac1a2cf1b6c05e331ac262e41718fb/examples/trajectory_generation/standing_humanoid.py)
- [examples/tutorials/00_replay_datasets.py](https://github.com/robfiras/loco-mujoco/blob/663605c5e1ac1a2cf1b6c05e331ac262e41718fb/examples/tutorials/00_replay_datasets.py)
- [examples/tutorials/01_creating_mujoco_env.py](https://github.com/robfiras/loco-mujoco/blob/663605c5e1ac1a2cf1b6c05e331ac262e41718fb/examples/tutorials/01_creating_mujoco_env.py)
- [examples/tutorials/02_creating_mjx_env.py](https://github.com/robfiras/loco-mujoco/blob/663605c5e1ac1a2cf1b6c05e331ac262e41718fb/examples/tutorials/02_creating_mjx_env.py)
- [examples/tutorials/04_creating_gymansium_env.py](https://github.com/robfiras/loco-mujoco/blob/663605c5e1ac1a2cf1b6c05e331ac262e41718fb/examples/tutorials/04_creating_gymansium_env.py)
- [examples/tutorials/05_changing_the_observation_space.py](https://github.com/robfiras/loco-mujoco/blob/663605c5e1ac1a2cf1b6c05e331ac262e41718fb/examples/tutorials/05_changing_the_observation_space.py)
- [examples/tutorials/06_changing_the_observation_space_grouping.py](https://github.com/robfiras/loco-mujoco/blob/663605c5e1ac1a2cf1b6c05e331ac262e41718fb/examples/tutorials/06_changing_the_observation_space_grouping.py)
- [examples/tutorials/07_changing_control_type.py](https://github.com/robfiras/loco-mujoco/blob/663605c5e1ac1a2cf1b6c05e331ac262e41718fb/examples/tutorials/07_changing_control_type.py)
- [examples/tutorials/08_domain_randomization.py](https://github.com/robfiras/loco-mujoco/blob/663605c5e1ac1a2cf1b6c05e331ac262e41718fb/examples/tutorials/08_domain_randomization.py)

本类识别 41 条。

## 测试与持续集成线索

- [tests/compute_expected_values.py](https://github.com/robfiras/loco-mujoco/blob/663605c5e1ac1a2cf1b6c05e331ac262e41718fb/tests/compute_expected_values.py)
- [tests/conftest.py](https://github.com/robfiras/loco-mujoco/blob/663605c5e1ac1a2cf1b6c05e331ac262e41718fb/tests/conftest.py)
- [tests/test_algorithms.py](https://github.com/robfiras/loco-mujoco/blob/663605c5e1ac1a2cf1b6c05e331ac262e41718fb/tests/test_algorithms.py)
- [tests/test_blender_integration.py](https://github.com/robfiras/loco-mujoco/blob/663605c5e1ac1a2cf1b6c05e331ac262e41718fb/tests/test_blender_integration.py)
- [tests/test_blender_scripts.py](https://github.com/robfiras/loco-mujoco/blob/663605c5e1ac1a2cf1b6c05e331ac262e41718fb/tests/test_blender_scripts.py)
- [tests/test_control_functions.py](https://github.com/robfiras/loco-mujoco/blob/663605c5e1ac1a2cf1b6c05e331ac262e41718fb/tests/test_control_functions.py)
- [tests/test_core_utils_helpers.py](https://github.com/robfiras/loco-mujoco/blob/663605c5e1ac1a2cf1b6c05e331ac262e41718fb/tests/test_core_utils_helpers.py)
- [tests/test_data_generation_utils.py](https://github.com/robfiras/loco-mujoco/blob/663605c5e1ac1a2cf1b6c05e331ac262e41718fb/tests/test_data_generation_utils.py)
- [tests/test_dataset_variables.py](https://github.com/robfiras/loco-mujoco/blob/663605c5e1ac1a2cf1b6c05e331ac262e41718fb/tests/test_dataset_variables.py)
- [tests/test_default_traj_offline.py](https://github.com/robfiras/loco-mujoco/blob/663605c5e1ac1a2cf1b6c05e331ac262e41718fb/tests/test_default_traj_offline.py)
- [tests/test_domain_randomizer.py](https://github.com/robfiras/loco-mujoco/blob/663605c5e1ac1a2cf1b6c05e331ac262e41718fb/tests/test_domain_randomizer.py)
- [tests/test_environment_construction.py](https://github.com/robfiras/loco-mujoco/blob/663605c5e1ac1a2cf1b6c05e331ac262e41718fb/tests/test_environment_construction.py)

本类识别 54 条。
