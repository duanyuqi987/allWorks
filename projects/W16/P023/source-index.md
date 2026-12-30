# P023 上游源码索引

课程周次 W16。真实提交为 cb1189039151c8aadaaa987b442da54383c87fab，Git 树有 2977 条文件或子模块记录。

[固定提交](https://github.com/carlosferrazza/humanoid-bench/tree/cb1189039151c8aadaaa987b442da54383c87fab) · [课程阅读要求](../../../inputs/EmbodiedAI_95_Labs_48Weeks/weeks/W16/P023_humanoid-bench/SOURCE_MAP.md)

以下入口来自该提交的文件树。调用链、可运行用例与测试结果见各项目验收记录。

## 课程提及路径

- [dreamerv3/LICENSE](https://github.com/carlosferrazza/humanoid-bench/blob/cb1189039151c8aadaaa987b442da54383c87fab/dreamerv3/LICENSE)
- [dreamerv3/README.md](https://github.com/carlosferrazza/humanoid-bench/blob/cb1189039151c8aadaaa987b442da54383c87fab/dreamerv3/README.md)
- [dreamerv3/setup.py](https://github.com/carlosferrazza/humanoid-bench/blob/cb1189039151c8aadaaa987b442da54383c87fab/dreamerv3/setup.py)
- [humanoid_bench/__init__.py](https://github.com/carlosferrazza/humanoid-bench/blob/cb1189039151c8aadaaa987b442da54383c87fab/humanoid_bench/__init__.py)
- [humanoid_bench/env.py](https://github.com/carlosferrazza/humanoid-bench/blob/cb1189039151c8aadaaa987b442da54383c87fab/humanoid_bench/env.py)
- [humanoid_bench/robots.py](https://github.com/carlosferrazza/humanoid-bench/blob/cb1189039151c8aadaaa987b442da54383c87fab/humanoid_bench/robots.py)
- [humanoid_bench/tasks.py](https://github.com/carlosferrazza/humanoid-bench/blob/cb1189039151c8aadaaa987b442da54383c87fab/humanoid_bench/tasks.py)
- [humanoid_bench/test_env.py](https://github.com/carlosferrazza/humanoid-bench/blob/cb1189039151c8aadaaa987b442da54383c87fab/humanoid_bench/test_env.py)
- [humanoid_bench/wrappers.py](https://github.com/carlosferrazza/humanoid-bench/blob/cb1189039151c8aadaaa987b442da54383c87fab/humanoid_bench/wrappers.py)
- [ppo/run_sb3_ppo.py](https://github.com/carlosferrazza/humanoid-bench/blob/cb1189039151c8aadaaa987b442da54383c87fab/ppo/run_sb3_ppo.py)
- [tdmpc2/.gitignore](https://github.com/carlosferrazza/humanoid-bench/blob/cb1189039151c8aadaaa987b442da54383c87fab/tdmpc2/.gitignore)
- [tdmpc2/CONTRIBUTING.md](https://github.com/carlosferrazza/humanoid-bench/blob/cb1189039151c8aadaaa987b442da54383c87fab/tdmpc2/CONTRIBUTING.md)

本类识别 2945 条。

## 依赖与许可证

- [LICENSE](https://github.com/carlosferrazza/humanoid-bench/blob/cb1189039151c8aadaaa987b442da54383c87fab/LICENSE)
- [README.md](https://github.com/carlosferrazza/humanoid-bench/blob/cb1189039151c8aadaaa987b442da54383c87fab/README.md)
- [setup.py](https://github.com/carlosferrazza/humanoid-bench/blob/cb1189039151c8aadaaa987b442da54383c87fab/setup.py)

本类识别 3 条。

## 官方示例线索

- [jaxrl_m/examples/mujoco/d4rl_utils.py](https://github.com/carlosferrazza/humanoid-bench/blob/cb1189039151c8aadaaa987b442da54383c87fab/jaxrl_m/examples/mujoco/d4rl_utils.py)
- [jaxrl_m/examples/mujoco/run_mujoco_sac.py](https://github.com/carlosferrazza/humanoid-bench/blob/cb1189039151c8aadaaa987b442da54383c87fab/jaxrl_m/examples/mujoco/run_mujoco_sac.py)
- [jaxrl_m/examples/mujoco/sac.py](https://github.com/carlosferrazza/humanoid-bench/blob/cb1189039151c8aadaaa987b442da54383c87fab/jaxrl_m/examples/mujoco/sac.py)

本类识别 3 条。

## 测试与持续集成线索

- [dreamerv3/embodied/tests/test_driver.py](https://github.com/carlosferrazza/humanoid-bench/blob/cb1189039151c8aadaaa987b442da54383c87fab/dreamerv3/embodied/tests/test_driver.py)
- [dreamerv3/embodied/tests/test_path.py](https://github.com/carlosferrazza/humanoid-bench/blob/cb1189039151c8aadaaa987b442da54383c87fab/dreamerv3/embodied/tests/test_path.py)
- [dreamerv3/embodied/tests/test_replay.py](https://github.com/carlosferrazza/humanoid-bench/blob/cb1189039151c8aadaaa987b442da54383c87fab/dreamerv3/embodied/tests/test_replay.py)
- [dreamerv3/embodied/tests/test_sampletree.py](https://github.com/carlosferrazza/humanoid-bench/blob/cb1189039151c8aadaaa987b442da54383c87fab/dreamerv3/embodied/tests/test_sampletree.py)
- [dreamerv3/embodied/tests/distr/test_process.py](https://github.com/carlosferrazza/humanoid-bench/blob/cb1189039151c8aadaaa987b442da54383c87fab/dreamerv3/embodied/tests/distr/test_process.py)
- [dreamerv3/embodied/tests/distr/test_server.py](https://github.com/carlosferrazza/humanoid-bench/blob/cb1189039151c8aadaaa987b442da54383c87fab/dreamerv3/embodied/tests/distr/test_server.py)
- [dreamerv3/embodied/tests/distr/test_thread.py](https://github.com/carlosferrazza/humanoid-bench/blob/cb1189039151c8aadaaa987b442da54383c87fab/dreamerv3/embodied/tests/distr/test_thread.py)
- [dreamerv3/embodied/tests/run/test_parallel.py](https://github.com/carlosferrazza/humanoid-bench/blob/cb1189039151c8aadaaa987b442da54383c87fab/dreamerv3/embodied/tests/run/test_parallel.py)
- [dreamerv3/embodied/tests/run/test_train.py](https://github.com/carlosferrazza/humanoid-bench/blob/cb1189039151c8aadaaa987b442da54383c87fab/dreamerv3/embodied/tests/run/test_train.py)
- [dreamerv3/embodied/tests/run/utils.py](https://github.com/carlosferrazza/humanoid-bench/blob/cb1189039151c8aadaaa987b442da54383c87fab/dreamerv3/embodied/tests/run/utils.py)

本类识别 10 条。
