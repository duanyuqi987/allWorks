# P030 上游源码索引

课程周次 W19。真实提交为 2d1b39bf761a8c4e9eac9b0594a34da493c41dfd，Git 树有 1690 条文件或子模块记录。

[固定提交](https://github.com/amazon-far/holosoma/tree/2d1b39bf761a8c4e9eac9b0594a34da493c41dfd) · [课程阅读要求](../../../inputs/EmbodiedAI_95_Labs_48Weeks/weeks/W19/P030_holosoma/SOURCE_MAP.md)

以下入口来自该提交的文件树。调用链、可运行用例与测试结果见各项目验收记录。

## 课程提及路径

- [src/holosoma/pyproject.toml](https://github.com/amazon-far/holosoma/blob/2d1b39bf761a8c4e9eac9b0594a34da493c41dfd/src/holosoma/pyproject.toml)
- [src/holosoma/README.md](https://github.com/amazon-far/holosoma/blob/2d1b39bf761a8c4e9eac9b0594a34da493c41dfd/src/holosoma/README.md)
- [src/holosoma/holosoma/__init__.py](https://github.com/amazon-far/holosoma/blob/2d1b39bf761a8c4e9eac9b0594a34da493c41dfd/src/holosoma/holosoma/__init__.py)
- [src/holosoma/holosoma/conftest.py](https://github.com/amazon-far/holosoma/blob/2d1b39bf761a8c4e9eac9b0594a34da493c41dfd/src/holosoma/holosoma/conftest.py)
- [src/holosoma/holosoma/eval_agent.py](https://github.com/amazon-far/holosoma/blob/2d1b39bf761a8c4e9eac9b0594a34da493c41dfd/src/holosoma/holosoma/eval_agent.py)
- [src/holosoma/holosoma/hooks.py](https://github.com/amazon-far/holosoma/blob/2d1b39bf761a8c4e9eac9b0594a34da493c41dfd/src/holosoma/holosoma/hooks.py)
- [src/holosoma/holosoma/py.typed](https://github.com/amazon-far/holosoma/blob/2d1b39bf761a8c4e9eac9b0594a34da493c41dfd/src/holosoma/holosoma/py.typed)
- [src/holosoma/holosoma/replay.py](https://github.com/amazon-far/holosoma/blob/2d1b39bf761a8c4e9eac9b0594a34da493c41dfd/src/holosoma/holosoma/replay.py)
- [src/holosoma/holosoma/run_sim.py](https://github.com/amazon-far/holosoma/blob/2d1b39bf761a8c4e9eac9b0594a34da493c41dfd/src/holosoma/holosoma/run_sim.py)
- [src/holosoma/holosoma/task_hooks.py](https://github.com/amazon-far/holosoma/blob/2d1b39bf761a8c4e9eac9b0594a34da493c41dfd/src/holosoma/holosoma/task_hooks.py)
- [src/holosoma/holosoma/train_agent.py](https://github.com/amazon-far/holosoma/blob/2d1b39bf761a8c4e9eac9b0594a34da493c41dfd/src/holosoma/holosoma/train_agent.py)
- [src/holosoma/tests/__init__.py](https://github.com/amazon-far/holosoma/blob/2d1b39bf761a8c4e9eac9b0594a34da493c41dfd/src/holosoma/tests/__init__.py)

本类识别 874 条。

## 依赖与许可证

- [LICENSE](https://github.com/amazon-far/holosoma/blob/2d1b39bf761a8c4e9eac9b0594a34da493c41dfd/LICENSE)
- [pyproject.toml](https://github.com/amazon-far/holosoma/blob/2d1b39bf761a8c4e9eac9b0594a34da493c41dfd/pyproject.toml)
- [README.md](https://github.com/amazon-far/holosoma/blob/2d1b39bf761a8c4e9eac9b0594a34da493c41dfd/README.md)

本类识别 3 条。

## 官方示例线索

- [src/holosoma/holosoma/examples/__init__.py](https://github.com/amazon-far/holosoma/blob/2d1b39bf761a8c4e9eac9b0594a34da493c41dfd/src/holosoma/holosoma/examples/__init__.py)
- [src/holosoma/holosoma/examples/object_managers_demo.py](https://github.com/amazon-far/holosoma/blob/2d1b39bf761a8c4e9eac9b0594a34da493c41dfd/src/holosoma/holosoma/examples/object_managers_demo.py)
- [src/holosoma_retargeting/holosoma_retargeting/examples/__init__.py](https://github.com/amazon-far/holosoma/blob/2d1b39bf761a8c4e9eac9b0594a34da493c41dfd/src/holosoma_retargeting/holosoma_retargeting/examples/__init__.py)
- [src/holosoma_retargeting/holosoma_retargeting/examples/parallel_robot_retarget.py](https://github.com/amazon-far/holosoma/blob/2d1b39bf761a8c4e9eac9b0594a34da493c41dfd/src/holosoma_retargeting/holosoma_retargeting/examples/parallel_robot_retarget.py)
- [src/holosoma_retargeting/holosoma_retargeting/examples/robot_retarget.py](https://github.com/amazon-far/holosoma/blob/2d1b39bf761a8c4e9eac9b0594a34da493c41dfd/src/holosoma_retargeting/holosoma_retargeting/examples/robot_retarget.py)

本类识别 5 条。

## 测试与持续集成线索

- [.github/workflows/_build-python-dist.yml](https://github.com/amazon-far/holosoma/blob/2d1b39bf761a8c4e9eac9b0594a34da493c41dfd/.github/workflows/_build-python-dist.yml)
- [.github/workflows/build-docker-images.yaml](https://github.com/amazon-far/holosoma/blob/2d1b39bf761a8c4e9eac9b0594a34da493c41dfd/.github/workflows/build-docker-images.yaml)
- [.github/workflows/docker-build.yaml](https://github.com/amazon-far/holosoma/blob/2d1b39bf761a8c4e9eac9b0594a34da493c41dfd/.github/workflows/docker-build.yaml)
- [.github/workflows/native-inference.yaml](https://github.com/amazon-far/holosoma/blob/2d1b39bf761a8c4e9eac9b0594a34da493c41dfd/.github/workflows/native-inference.yaml)
- [.github/workflows/nightly-training.yaml](https://github.com/amazon-far/holosoma/blob/2d1b39bf761a8c4e9eac9b0594a34da493c41dfd/.github/workflows/nightly-training.yaml)
- [.github/workflows/promote-docker-images.yaml](https://github.com/amazon-far/holosoma/blob/2d1b39bf761a8c4e9eac9b0594a34da493c41dfd/.github/workflows/promote-docker-images.yaml)
- [.github/workflows/publish-holosoma-inference.yml](https://github.com/amazon-far/holosoma/blob/2d1b39bf761a8c4e9eac9b0594a34da493c41dfd/.github/workflows/publish-holosoma-inference.yml)
- [.github/workflows/publish-holosoma-retargeting.yml](https://github.com/amazon-far/holosoma/blob/2d1b39bf761a8c4e9eac9b0594a34da493c41dfd/.github/workflows/publish-holosoma-retargeting.yml)
- [.github/workflows/publish-holosoma.yml](https://github.com/amazon-far/holosoma/blob/2d1b39bf761a8c4e9eac9b0594a34da493c41dfd/.github/workflows/publish-holosoma.yml)
- [.github/workflows/pytest.yaml](https://github.com/amazon-far/holosoma/blob/2d1b39bf761a8c4e9eac9b0594a34da493c41dfd/.github/workflows/pytest.yaml)
- [.github/workflows/static-checks.yaml](https://github.com/amazon-far/holosoma/blob/2d1b39bf761a8c4e9eac9b0594a34da493c41dfd/.github/workflows/static-checks.yaml)
- [.github/workflows/test-combined-image.yaml](https://github.com/amazon-far/holosoma/blob/2d1b39bf761a8c4e9eac9b0594a34da493c41dfd/.github/workflows/test-combined-image.yaml)

本类识别 427 条。
