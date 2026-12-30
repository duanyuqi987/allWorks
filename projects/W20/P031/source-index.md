# P031 上游源码索引

课程周次 W20。真实提交为 83485ee431d67abd90f3d7032e917df368bef05f，Git 树有 458 条文件或子模块记录。

[固定提交](https://github.com/NVIDIA/Isaac-GR00T/tree/83485ee431d67abd90f3d7032e917df368bef05f) · [课程阅读要求](../../../inputs/EmbodiedAI_95_Labs_48Weeks/weeks/W20/P031_isaac-gr00t/SOURCE_MAP.md)

以下入口来自该提交的文件树。调用链、可运行用例与测试结果见各项目验收记录。

## 课程提及路径

- [examples/finetune.sh](https://github.com/NVIDIA/Isaac-GR00T/blob/83485ee431d67abd90f3d7032e917df368bef05f/examples/finetune.sh)
- [gr00t/__init__.py](https://github.com/NVIDIA/Isaac-GR00T/blob/83485ee431d67abd90f3d7032e917df368bef05f/gr00t/__init__.py)
- [examples/DROID/main_gr00t.py](https://github.com/NVIDIA/Isaac-GR00T/blob/83485ee431d67abd90f3d7032e917df368bef05f/examples/DROID/main_gr00t.py)
- [examples/DROID/README.md](https://github.com/NVIDIA/Isaac-GR00T/blob/83485ee431d67abd90f3d7032e917df368bef05f/examples/DROID/README.md)
- [examples/DROID/server_client.py](https://github.com/NVIDIA/Isaac-GR00T/blob/83485ee431d67abd90f3d7032e917df368bef05f/examples/DROID/server_client.py)
- [examples/DROID/utils.py](https://github.com/NVIDIA/Isaac-GR00T/blob/83485ee431d67abd90f3d7032e917df368bef05f/examples/DROID/utils.py)
- [examples/GR00TWholeBodyControl/README.md](https://github.com/NVIDIA/Isaac-GR00T/blob/83485ee431d67abd90f3d7032e917df368bef05f/examples/GR00TWholeBodyControl/README.md)
- [examples/LIBERO/modality.json](https://github.com/NVIDIA/Isaac-GR00T/blob/83485ee431d67abd90f3d7032e917df368bef05f/examples/LIBERO/modality.json)
- [examples/LIBERO/README.md](https://github.com/NVIDIA/Isaac-GR00T/blob/83485ee431d67abd90f3d7032e917df368bef05f/examples/LIBERO/README.md)
- [examples/mask-guided-background-suppression/README.md](https://github.com/NVIDIA/Isaac-GR00T/blob/83485ee431d67abd90f3d7032e917df368bef05f/examples/mask-guided-background-suppression/README.md)
- [examples/mask-guided-background-suppression/so101_config.py](https://github.com/NVIDIA/Isaac-GR00T/blob/83485ee431d67abd90f3d7032e917df368bef05f/examples/mask-guided-background-suppression/so101_config.py)
- [examples/mask-guided-background-suppression/test_extra_augmentation.py](https://github.com/NVIDIA/Isaac-GR00T/blob/83485ee431d67abd90f3d7032e917df368bef05f/examples/mask-guided-background-suppression/test_extra_augmentation.py)

本类识别 168 条。

## 依赖与许可证

- [LICENSE](https://github.com/NVIDIA/Isaac-GR00T/blob/83485ee431d67abd90f3d7032e917df368bef05f/LICENSE)
- [pyproject.toml](https://github.com/NVIDIA/Isaac-GR00T/blob/83485ee431d67abd90f3d7032e917df368bef05f/pyproject.toml)
- [README.md](https://github.com/NVIDIA/Isaac-GR00T/blob/83485ee431d67abd90f3d7032e917df368bef05f/README.md)

本类识别 3 条。

## 官方示例线索

- [examples/finetune.sh](https://github.com/NVIDIA/Isaac-GR00T/blob/83485ee431d67abd90f3d7032e917df368bef05f/examples/finetune.sh)
- [examples/DROID/main_gr00t.py](https://github.com/NVIDIA/Isaac-GR00T/blob/83485ee431d67abd90f3d7032e917df368bef05f/examples/DROID/main_gr00t.py)
- [examples/DROID/server_client.py](https://github.com/NVIDIA/Isaac-GR00T/blob/83485ee431d67abd90f3d7032e917df368bef05f/examples/DROID/server_client.py)
- [examples/DROID/utils.py](https://github.com/NVIDIA/Isaac-GR00T/blob/83485ee431d67abd90f3d7032e917df368bef05f/examples/DROID/utils.py)
- [examples/mask-guided-background-suppression/so101_config.py](https://github.com/NVIDIA/Isaac-GR00T/blob/83485ee431d67abd90f3d7032e917df368bef05f/examples/mask-guided-background-suppression/so101_config.py)
- [examples/mask-guided-background-suppression/test_extra_augmentation.py](https://github.com/NVIDIA/Isaac-GR00T/blob/83485ee431d67abd90f3d7032e917df368bef05f/examples/mask-guided-background-suppression/test_extra_augmentation.py)
- [examples/rebot-arm-dm/eval_rebot_arm_dm.py](https://github.com/NVIDIA/Isaac-GR00T/blob/83485ee431d67abd90f3d7032e917df368bef05f/examples/rebot-arm-dm/eval_rebot_arm_dm.py)
- [examples/rebot-arm-dm/rebot_config.py](https://github.com/NVIDIA/Isaac-GR00T/blob/83485ee431d67abd90f3d7032e917df368bef05f/examples/rebot-arm-dm/rebot_config.py)
- [examples/SimplerEnv/convert_av1_to_h264.py](https://github.com/NVIDIA/Isaac-GR00T/blob/83485ee431d67abd90f3d7032e917df368bef05f/examples/SimplerEnv/convert_av1_to_h264.py)
- [examples/SO100/so100_config.py](https://github.com/NVIDIA/Isaac-GR00T/blob/83485ee431d67abd90f3d7032e917df368bef05f/examples/SO100/so100_config.py)
- [tests/examples/__init__.py](https://github.com/NVIDIA/Isaac-GR00T/blob/83485ee431d67abd90f3d7032e917df368bef05f/tests/examples/__init__.py)
- [tests/examples/test_droid.py](https://github.com/NVIDIA/Isaac-GR00T/blob/83485ee431d67abd90f3d7032e917df368bef05f/tests/examples/test_droid.py)

本类识别 17 条。

## 测试与持续集成线索

- [tests/__init__.py](https://github.com/NVIDIA/Isaac-GR00T/blob/83485ee431d67abd90f3d7032e917df368bef05f/tests/__init__.py)
- [tests/conftest.py](https://github.com/NVIDIA/Isaac-GR00T/blob/83485ee431d67abd90f3d7032e917df368bef05f/tests/conftest.py)
- [.github/workflows/main.yml](https://github.com/NVIDIA/Isaac-GR00T/blob/83485ee431d67abd90f3d7032e917df368bef05f/.github/workflows/main.yml)
- [tests/examples/__init__.py](https://github.com/NVIDIA/Isaac-GR00T/blob/83485ee431d67abd90f3d7032e917df368bef05f/tests/examples/__init__.py)
- [tests/examples/test_droid.py](https://github.com/NVIDIA/Isaac-GR00T/blob/83485ee431d67abd90f3d7032e917df368bef05f/tests/examples/test_droid.py)
- [tests/examples/test_libero.py](https://github.com/NVIDIA/Isaac-GR00T/blob/83485ee431d67abd90f3d7032e917df368bef05f/tests/examples/test_libero.py)
- [tests/examples/test_robocasa.py](https://github.com/NVIDIA/Isaac-GR00T/blob/83485ee431d67abd90f3d7032e917df368bef05f/tests/examples/test_robocasa.py)
- [tests/examples/test_robocasa_gr1_tabletop.py](https://github.com/NVIDIA/Isaac-GR00T/blob/83485ee431d67abd90f3d7032e917df368bef05f/tests/examples/test_robocasa_gr1_tabletop.py)
- [tests/examples/test_simplerenv.py](https://github.com/NVIDIA/Isaac-GR00T/blob/83485ee431d67abd90f3d7032e917df368bef05f/tests/examples/test_simplerenv.py)
- [tests/examples/test_so100.py](https://github.com/NVIDIA/Isaac-GR00T/blob/83485ee431d67abd90f3d7032e917df368bef05f/tests/examples/test_so100.py)
- [tests/getting_started/test_data_config_md.py](https://github.com/NVIDIA/Isaac-GR00T/blob/83485ee431d67abd90f3d7032e917df368bef05f/tests/getting_started/test_data_config_md.py)
- [tests/getting_started/test_finetune_new_embodiment_md.py](https://github.com/NVIDIA/Isaac-GR00T/blob/83485ee431d67abd90f3d7032e917df368bef05f/tests/getting_started/test_finetune_new_embodiment_md.py)

本类识别 103 条。
