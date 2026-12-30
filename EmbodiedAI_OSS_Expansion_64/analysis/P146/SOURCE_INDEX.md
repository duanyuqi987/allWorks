# P146 leggedrobotics/wild_visual_navigation 上游源码入口

固定提交 `3d6d9d95d3b322956de4e9294e04639cfe30b3cd`，本次读取了 160 个实际检出文件。
Python 解析通过 104 个，失败 0 个。使用 Python 3.12.13。
本节是静态检查。执行官方案例、构建扩展和运行上游测试均以对应阶段的实测为准。

## 构建与环境清单

- [pyproject.toml](https://github.com/leggedrobotics/wild_visual_navigation/blob/3d6d9d95d3b322956de4e9294e04639cfe30b3cd/pyproject.toml)
- [setup.py](https://github.com/leggedrobotics/wild_visual_navigation/blob/3d6d9d95d3b322956de4e9294e04639cfe30b3cd/setup.py)
- [wild_visual_navigation_anymal/CMakeLists.txt](https://github.com/leggedrobotics/wild_visual_navigation/blob/3d6d9d95d3b322956de4e9294e04639cfe30b3cd/wild_visual_navigation_anymal/CMakeLists.txt)
- [wild_visual_navigation_anymal/package.xml](https://github.com/leggedrobotics/wild_visual_navigation/blob/3d6d9d95d3b322956de4e9294e04639cfe30b3cd/wild_visual_navigation_anymal/package.xml)
- [wild_visual_navigation_jackal/CMakeLists.txt](https://github.com/leggedrobotics/wild_visual_navigation/blob/3d6d9d95d3b322956de4e9294e04639cfe30b3cd/wild_visual_navigation_jackal/CMakeLists.txt)
- [wild_visual_navigation_jackal/package.xml](https://github.com/leggedrobotics/wild_visual_navigation/blob/3d6d9d95d3b322956de4e9294e04639cfe30b3cd/wild_visual_navigation_jackal/package.xml)
- [wild_visual_navigation_msgs/CMakeLists.txt](https://github.com/leggedrobotics/wild_visual_navigation/blob/3d6d9d95d3b322956de4e9294e04639cfe30b3cd/wild_visual_navigation_msgs/CMakeLists.txt)
- [wild_visual_navigation_msgs/package.xml](https://github.com/leggedrobotics/wild_visual_navigation/blob/3d6d9d95d3b322956de4e9294e04639cfe30b3cd/wild_visual_navigation_msgs/package.xml)
- [wild_visual_navigation_ros/CMakeLists.txt](https://github.com/leggedrobotics/wild_visual_navigation/blob/3d6d9d95d3b322956de4e9294e04639cfe30b3cd/wild_visual_navigation_ros/CMakeLists.txt)
- [wild_visual_navigation_ros/package.xml](https://github.com/leggedrobotics/wild_visual_navigation/blob/3d6d9d95d3b322956de4e9294e04639cfe30b3cd/wild_visual_navigation_ros/package.xml)
- [wild_visual_navigation_ros/setup.py](https://github.com/leggedrobotics/wild_visual_navigation/blob/3d6d9d95d3b322956de4e9294e04639cfe30b3cd/wild_visual_navigation_ros/setup.py)

## 上游样例候选

当前检出范围内未发现。

## 上游测试候选

- [tests/test_confidence_generator.py](https://github.com/leggedrobotics/wild_visual_navigation/blob/3d6d9d95d3b322956de4e9294e04639cfe30b3cd/tests/test_confidence_generator.py)
- [tests/test_configuration.py](https://github.com/leggedrobotics/wild_visual_navigation/blob/3d6d9d95d3b322956de4e9294e04639cfe30b3cd/tests/test_configuration.py)
- [tests/test_dataset_shape.py](https://github.com/leggedrobotics/wild_visual_navigation/blob/3d6d9d95d3b322956de4e9294e04639cfe30b3cd/tests/test_dataset_shape.py)
- [tests/test_dino_interfacer.py](https://github.com/leggedrobotics/wild_visual_navigation/blob/3d6d9d95d3b322956de4e9294e04639cfe30b3cd/tests/test_dino_interfacer.py)
- [tests/test_dino_time.py](https://github.com/leggedrobotics/wild_visual_navigation/blob/3d6d9d95d3b322956de4e9294e04639cfe30b3cd/tests/test_dino_time.py)
- [tests/test_dino_time_settings.py](https://github.com/leggedrobotics/wild_visual_navigation/blob/3d6d9d95d3b322956de4e9294e04639cfe30b3cd/tests/test_dino_time_settings.py)
- [tests/test_feature_extractor.py](https://github.com/leggedrobotics/wild_visual_navigation/blob/3d6d9d95d3b322956de4e9294e04639cfe30b3cd/tests/test_feature_extractor.py)
- [tests/test_image_projector.py](https://github.com/leggedrobotics/wild_visual_navigation/blob/3d6d9d95d3b322956de4e9294e04639cfe30b3cd/tests/test_image_projector.py)
- [tests/test_kornia.py](https://github.com/leggedrobotics/wild_visual_navigation/blob/3d6d9d95d3b322956de4e9294e04639cfe30b3cd/tests/test_kornia.py)
- [tests/test_monitoring.py](https://github.com/leggedrobotics/wild_visual_navigation/blob/3d6d9d95d3b322956de4e9294e04639cfe30b3cd/tests/test_monitoring.py)
- [tests/test_optical_flow.py](https://github.com/leggedrobotics/wild_visual_navigation/blob/3d6d9d95d3b322956de4e9294e04639cfe30b3cd/tests/test_optical_flow.py)
- [tests/test_stego_interfacer.py](https://github.com/leggedrobotics/wild_visual_navigation/blob/3d6d9d95d3b322956de4e9294e04639cfe30b3cd/tests/test_stego_interfacer.py)

## 主要 Python 文件与入口符号

- [quick_start.py](https://github.com/leggedrobotics/wild_visual_navigation/blob/3d6d9d95d3b322956de4e9294e04639cfe30b3cd/quick_start.py) · `parse_folders`
- [.deprecated/dataset/graph_trav_dataset.py](https://github.com/leggedrobotics/wild_visual_navigation/blob/3d6d9d95d3b322956de4e9294e04639cfe30b3cd/.deprecated/dataset/graph_trav_dataset.py) · `GraphTravAblationDataset`、`GraphTravAblationDatasetInMemory`、`get_ablation_module`
- [.deprecated/general/training_routine.py](https://github.com/leggedrobotics/wild_visual_navigation/blob/3d6d9d95d3b322956de4e9294e04639cfe30b3cd/.deprecated/general/training_routine.py) · `training_routine`
- [.deprecated/lightning/lightning_module.py](https://github.com/leggedrobotics/wild_visual_navigation/blob/3d6d9d95d3b322956de4e9294e04639cfe30b3cd/.deprecated/lightning/lightning_module.py) · `LightningTrav`
- [.deprecated/scripts/train_optuna.py](https://github.com/leggedrobotics/wild_visual_navigation/blob/3d6d9d95d3b322956de4e9294e04639cfe30b3cd/.deprecated/scripts/train_optuna.py) · `objective`
- [.deprecated/utils/dataset_info.py](https://github.com/leggedrobotics/wild_visual_navigation/blob/3d6d9d95d3b322956de4e9294e04639cfe30b3cd/.deprecated/utils/dataset_info.py) · `dataset_play`
- [.deprecated/utils/klt_tracker.py](https://github.com/leggedrobotics/wild_visual_navigation/blob/3d6d9d95d3b322956de4e9294e04639cfe30b3cd/.deprecated/utils/klt_tracker.py) · `interp2_torch_batch`、`KLTTrackerOpenCV`、`KLTTracker`
- [.deprecated/utils/metric_logger.py](https://github.com/leggedrobotics/wild_visual_navigation/blob/3d6d9d95d3b322956de4e9294e04639cfe30b3cd/.deprecated/utils/metric_logger.py) · `MetricLogger`
- [wild_visual_navigation/cfg/experiment_params.py](https://github.com/leggedrobotics/wild_visual_navigation/blob/3d6d9d95d3b322956de4e9294e04639cfe30b3cd/wild_visual_navigation/cfg/experiment_params.py) · `ExperimentParams`
- [wild_visual_navigation/cfg/global_params.py](https://github.com/leggedrobotics/wild_visual_navigation/blob/3d6d9d95d3b322956de4e9294e04639cfe30b3cd/wild_visual_navigation/cfg/global_params.py) · `GlobalEnvironmentParams`、`get_global_env_params`
- [wild_visual_navigation/cfg/ros_params.py](https://github.com/leggedrobotics/wild_visual_navigation/blob/3d6d9d95d3b322956de4e9294e04639cfe30b3cd/wild_visual_navigation/cfg/ros_params.py) · `RosLearningNodeParams`、`RosFeatureExtractorNodeParams`
- [wild_visual_navigation/feature_extractor/dino_interface.py](https://github.com/leggedrobotics/wild_visual_navigation/blob/3d6d9d95d3b322956de4e9294e04639cfe30b3cd/wild_visual_navigation/feature_extractor/dino_interface.py) · `DinoInterface`、`run_dino_interfacer`
