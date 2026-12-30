# P012 上游源码索引

课程周次 W27。真实提交为 d647e1b67d7504efd186896ecce9e99574dbd916，Git 树有 58 条文件或子模块记录。

[固定提交](https://github.com/learnsyslab/gym-pybullet-drones/tree/d647e1b67d7504efd186896ecce9e99574dbd916) · [课程阅读要求](../../../inputs/EmbodiedAI_95_Labs_48Weeks/weeks/W27/P012_gym-pybullet-drones/SOURCE_MAP.md)

以下入口来自该提交的文件树。调用链、可运行用例与测试结果见各项目验收记录。

## 课程提及路径

- [gym_pybullet_drones/envs/__init__.py](https://github.com/learnsyslab/gym-pybullet-drones/blob/d647e1b67d7504efd186896ecce9e99574dbd916/gym_pybullet_drones/envs/__init__.py)
- [gym_pybullet_drones/envs/BaseAviary.py](https://github.com/learnsyslab/gym-pybullet-drones/blob/d647e1b67d7504efd186896ecce9e99574dbd916/gym_pybullet_drones/envs/BaseAviary.py)
- [gym_pybullet_drones/envs/BaseRLAviary.py](https://github.com/learnsyslab/gym-pybullet-drones/blob/d647e1b67d7504efd186896ecce9e99574dbd916/gym_pybullet_drones/envs/BaseRLAviary.py)
- [gym_pybullet_drones/envs/BetaAviary.py](https://github.com/learnsyslab/gym-pybullet-drones/blob/d647e1b67d7504efd186896ecce9e99574dbd916/gym_pybullet_drones/envs/BetaAviary.py)
- [gym_pybullet_drones/envs/CtrlAviary.py](https://github.com/learnsyslab/gym-pybullet-drones/blob/d647e1b67d7504efd186896ecce9e99574dbd916/gym_pybullet_drones/envs/CtrlAviary.py)
- [gym_pybullet_drones/envs/HoverAviary.py](https://github.com/learnsyslab/gym-pybullet-drones/blob/d647e1b67d7504efd186896ecce9e99574dbd916/gym_pybullet_drones/envs/HoverAviary.py)
- [gym_pybullet_drones/envs/MultiHoverAviary.py](https://github.com/learnsyslab/gym-pybullet-drones/blob/d647e1b67d7504efd186896ecce9e99574dbd916/gym_pybullet_drones/envs/MultiHoverAviary.py)
- [gym_pybullet_drones/envs/VelocityAviary.py](https://github.com/learnsyslab/gym-pybullet-drones/blob/d647e1b67d7504efd186896ecce9e99574dbd916/gym_pybullet_drones/envs/VelocityAviary.py)

本类识别 8 条。

## 依赖与许可证

- [LICENSE](https://github.com/learnsyslab/gym-pybullet-drones/blob/d647e1b67d7504efd186896ecce9e99574dbd916/LICENSE)
- [pyproject.toml](https://github.com/learnsyslab/gym-pybullet-drones/blob/d647e1b67d7504efd186896ecce9e99574dbd916/pyproject.toml)
- [README.md](https://github.com/learnsyslab/gym-pybullet-drones/blob/d647e1b67d7504efd186896ecce9e99574dbd916/README.md)

本类识别 3 条。

## 官方示例线索

- [gym_pybullet_drones/examples/__init__.py](https://github.com/learnsyslab/gym-pybullet-drones/blob/d647e1b67d7504efd186896ecce9e99574dbd916/gym_pybullet_drones/examples/__init__.py)
- [gym_pybullet_drones/examples/beta.py](https://github.com/learnsyslab/gym-pybullet-drones/blob/d647e1b67d7504efd186896ecce9e99574dbd916/gym_pybullet_drones/examples/beta.py)
- [gym_pybullet_drones/examples/debug.py](https://github.com/learnsyslab/gym-pybullet-drones/blob/d647e1b67d7504efd186896ecce9e99574dbd916/gym_pybullet_drones/examples/debug.py)
- [gym_pybullet_drones/examples/downwash.py](https://github.com/learnsyslab/gym-pybullet-drones/blob/d647e1b67d7504efd186896ecce9e99574dbd916/gym_pybullet_drones/examples/downwash.py)
- [gym_pybullet_drones/examples/learn.py](https://github.com/learnsyslab/gym-pybullet-drones/blob/d647e1b67d7504efd186896ecce9e99574dbd916/gym_pybullet_drones/examples/learn.py)
- [gym_pybullet_drones/examples/mrac.py](https://github.com/learnsyslab/gym-pybullet-drones/blob/d647e1b67d7504efd186896ecce9e99574dbd916/gym_pybullet_drones/examples/mrac.py)
- [gym_pybullet_drones/examples/pettingzoo_multiagent.py](https://github.com/learnsyslab/gym-pybullet-drones/blob/d647e1b67d7504efd186896ecce9e99574dbd916/gym_pybullet_drones/examples/pettingzoo_multiagent.py)
- [gym_pybullet_drones/examples/pid.py](https://github.com/learnsyslab/gym-pybullet-drones/blob/d647e1b67d7504efd186896ecce9e99574dbd916/gym_pybullet_drones/examples/pid.py)
- [gym_pybullet_drones/examples/pid_velocity.py](https://github.com/learnsyslab/gym-pybullet-drones/blob/d647e1b67d7504efd186896ecce9e99574dbd916/gym_pybullet_drones/examples/pid_velocity.py)
- [gym_pybullet_drones/examples/play.py](https://github.com/learnsyslab/gym-pybullet-drones/blob/d647e1b67d7504efd186896ecce9e99574dbd916/gym_pybullet_drones/examples/play.py)

本类识别 10 条。

## 测试与持续集成线索

- [tests/test_build.py](https://github.com/learnsyslab/gym-pybullet-drones/blob/d647e1b67d7504efd186896ecce9e99574dbd916/tests/test_build.py)
- [tests/test_controllers.py](https://github.com/learnsyslab/gym-pybullet-drones/blob/d647e1b67d7504efd186896ecce9e99574dbd916/tests/test_controllers.py)
- [tests/test_examples.py](https://github.com/learnsyslab/gym-pybullet-drones/blob/d647e1b67d7504efd186896ecce9e99574dbd916/tests/test_examples.py)
- [tests/test_pettingzoo.py](https://github.com/learnsyslab/gym-pybullet-drones/blob/d647e1b67d7504efd186896ecce9e99574dbd916/tests/test_pettingzoo.py)
- [tests/test_reset.py](https://github.com/learnsyslab/gym-pybullet-drones/blob/d647e1b67d7504efd186896ecce9e99574dbd916/tests/test_reset.py)
- [tests/test_spaces.py](https://github.com/learnsyslab/gym-pybullet-drones/blob/d647e1b67d7504efd186896ecce9e99574dbd916/tests/test_spaces.py)
- [tests/test_vision_attr.py](https://github.com/learnsyslab/gym-pybullet-drones/blob/d647e1b67d7504efd186896ecce9e99574dbd916/tests/test_vision_attr.py)
- [.github/workflows/test.yml](https://github.com/learnsyslab/gym-pybullet-drones/blob/d647e1b67d7504efd186896ecce9e99574dbd916/.github/workflows/test.yml)

本类识别 8 条。
