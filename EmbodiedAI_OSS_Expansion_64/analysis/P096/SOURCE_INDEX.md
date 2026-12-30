# P096 google-deepmind/mujoco 上游源码入口

固定提交 `de0e1b204e988a2a014e24dcf17883f272fc119c`，本次读取了 160 个实际检出文件。
Python 解析通过 2 个，失败 0 个。使用 Python 3.12.13。
本节是静态检查。执行官方案例、构建扩展和运行上游测试均以对应阶段的实测为准。

## 构建与环境清单

- [sample/CMakeLists.txt](https://github.com/google-deepmind/mujoco/blob/de0e1b204e988a2a014e24dcf17883f272fc119c/sample/CMakeLists.txt)
- [test/engine/CMakeLists.txt](https://github.com/google-deepmind/mujoco/blob/de0e1b204e988a2a014e24dcf17883f272fc119c/test/engine/CMakeLists.txt)

## 上游样例候选

- [sample/basic.cc](https://github.com/google-deepmind/mujoco/blob/de0e1b204e988a2a014e24dcf17883f272fc119c/sample/basic.cc)
- [sample/compile.cc](https://github.com/google-deepmind/mujoco/blob/de0e1b204e988a2a014e24dcf17883f272fc119c/sample/compile.cc)
- [sample/dependencies.cc](https://github.com/google-deepmind/mujoco/blob/de0e1b204e988a2a014e24dcf17883f272fc119c/sample/dependencies.cc)
- [sample/render.cc](https://github.com/google-deepmind/mujoco/blob/de0e1b204e988a2a014e24dcf17883f272fc119c/sample/render.cc)
- [sample/testspeed.cc](https://github.com/google-deepmind/mujoco/blob/de0e1b204e988a2a014e24dcf17883f272fc119c/sample/testspeed.cc)

## 上游测试候选

- [test/engine/boxbox_legacy.c](https://github.com/google-deepmind/mujoco/blob/de0e1b204e988a2a014e24dcf17883f272fc119c/test/engine/boxbox_legacy.c)
- [test/engine/engine_cg_convergence_test.cc](https://github.com/google-deepmind/mujoco/blob/de0e1b204e988a2a014e24dcf17883f272fc119c/test/engine/engine_cg_convergence_test.cc)
- [test/engine/engine_collision_box_fuzz_test.cc](https://github.com/google-deepmind/mujoco/blob/de0e1b204e988a2a014e24dcf17883f272fc119c/test/engine/engine_collision_box_fuzz_test.cc)
- [test/engine/engine_collision_box_test.cc](https://github.com/google-deepmind/mujoco/blob/de0e1b204e988a2a014e24dcf17883f272fc119c/test/engine/engine_collision_box_test.cc)
- [test/engine/engine_collision_continuous_test.cc](https://github.com/google-deepmind/mujoco/blob/de0e1b204e988a2a014e24dcf17883f272fc119c/test/engine/engine_collision_continuous_test.cc)
- [test/engine/engine_collision_convex_test.cc](https://github.com/google-deepmind/mujoco/blob/de0e1b204e988a2a014e24dcf17883f272fc119c/test/engine/engine_collision_convex_test.cc)
- [test/engine/engine_collision_driver_test.cc](https://github.com/google-deepmind/mujoco/blob/de0e1b204e988a2a014e24dcf17883f272fc119c/test/engine/engine_collision_driver_test.cc)
- [test/engine/engine_collision_gjk_test.cc](https://github.com/google-deepmind/mujoco/blob/de0e1b204e988a2a014e24dcf17883f272fc119c/test/engine/engine_collision_gjk_test.cc)
- [test/engine/engine_collision_sdf_test.cc](https://github.com/google-deepmind/mujoco/blob/de0e1b204e988a2a014e24dcf17883f272fc119c/test/engine/engine_collision_sdf_test.cc)
- [test/engine/engine_core_constraint_test.cc](https://github.com/google-deepmind/mujoco/blob/de0e1b204e988a2a014e24dcf17883f272fc119c/test/engine/engine_core_constraint_test.cc)
- [test/engine/engine_core_smooth_test.cc](https://github.com/google-deepmind/mujoco/blob/de0e1b204e988a2a014e24dcf17883f272fc119c/test/engine/engine_core_smooth_test.cc)
- [test/engine/engine_core_util_test.cc](https://github.com/google-deepmind/mujoco/blob/de0e1b204e988a2a014e24dcf17883f272fc119c/test/engine/engine_core_util_test.cc)

## 主要 Python 文件与入口符号

- [python/mujoco/rollout.py](https://github.com/google-deepmind/mujoco/blob/de0e1b204e988a2a014e24dcf17883f272fc119c/python/mujoco/rollout.py) · `Rollout`、`shutdown_persistent_pool`、`rollout`、`_check_must_be_numeric`、`_check_number_of_dimensions`、`_check_trailing_dimension`
- [python/mujoco/rollout_test.py](https://github.com/google-deepmind/mujoco/blob/de0e1b204e988a2a014e24dcf17883f272fc119c/python/mujoco/rollout_test.py) · `randn`、`empty`、`zeros`、`MuJoCoRolloutTest`、`get_state`、`step`
