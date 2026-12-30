# P143 openvla/openvla 上游源码入口

固定提交 `c8f03f48af692657d3060c19588038c7220e9af9`，本次读取了 106 个实际检出文件。
Python 解析通过 97 个，失败 0 个。使用 Python 3.12.13。
本节是静态检查。执行官方案例、构建扩展和运行上游测试均以对应阶段的实测为准。

## 构建与环境清单

- [Makefile](https://github.com/openvla/openvla/blob/c8f03f48af692657d3060c19588038c7220e9af9/Makefile)
- [pyproject.toml](https://github.com/openvla/openvla/blob/c8f03f48af692657d3060c19588038c7220e9af9/pyproject.toml)

## 上游样例候选

当前检出范围内未发现。

## 上游测试候选

当前检出范围内未发现。

## 主要 Python 文件与入口符号

- [scripts/generate.py](https://github.com/openvla/openvla/blob/c8f03f48af692657d3060c19588038c7220e9af9/scripts/generate.py) · `GenerateConfig`、`generate`
- [scripts/preprocess.py](https://github.com/openvla/openvla/blob/c8f03f48af692657d3060c19588038c7220e9af9/scripts/preprocess.py) · `PreprocessConfig`、`preprocess`
- [scripts/pretrain.py](https://github.com/openvla/openvla/blob/c8f03f48af692657d3060c19588038c7220e9af9/scripts/pretrain.py) · `PretrainConfig`、`pretrain`
- [vla-scripts/deploy.py](https://github.com/openvla/openvla/blob/c8f03f48af692657d3060c19588038c7220e9af9/vla-scripts/deploy.py) · `get_openvla_prompt`、`OpenVLAServer`、`DeployConfig`、`deploy`
- [vla-scripts/finetune.py](https://github.com/openvla/openvla/blob/c8f03f48af692657d3060c19588038c7220e9af9/vla-scripts/finetune.py) · `FinetuneConfig`、`finetune`
- [vla-scripts/train.py](https://github.com/openvla/openvla/blob/c8f03f48af692657d3060c19588038c7220e9af9/vla-scripts/train.py) · `TrainConfig`、`train`
- [experiments/robot/openvla_utils.py](https://github.com/openvla/openvla/blob/c8f03f48af692657d3060c19588038c7220e9af9/experiments/robot/openvla_utils.py) · `get_vla`、`get_processor`、`crop_and_resize`、`get_vla_action`
- [experiments/robot/robot_utils.py](https://github.com/openvla/openvla/blob/c8f03f48af692657d3060c19588038c7220e9af9/experiments/robot/robot_utils.py) · `set_seed_everywhere`、`get_model`、`get_image_resize_size`、`get_action`、`normalize_gripper_action`、`invert_gripper_action`
- [prismatic/conf/datasets.py](https://github.com/openvla/openvla/blob/c8f03f48af692657d3060c19588038c7220e9af9/prismatic/conf/datasets.py) · `DatasetConfig`、`LLaVa_V15_Config`、`LLaVa_Multimodal_Only_Config`、`LLaVa_LVIS4V_Config`、`LLaVa_LRV_Config`、`LLaVa_LVIS4V_LRV_Config`
- [prismatic/conf/models.py](https://github.com/openvla/openvla/blob/c8f03f48af692657d3060c19588038c7220e9af9/prismatic/conf/models.py) · `ModelConfig`、`LLaVa_v15_Reproduction_7B`、`LLaVa_v15_Reproduction_13B`、`Exp_7B_One_Stage`、`Exp_13B_One_Stage`、`Exp_7B_Full_Finetune_Multi_Stage`
- [prismatic/conf/vla.py](https://github.com/openvla/openvla/blob/c8f03f48af692657d3060c19588038c7220e9af9/prismatic/conf/vla.py) · `VLAConfig`、`Exp_SigLIP_224px_Bridge`、`Exp_FreezeVIT_SigLIP_224px_Bridge`、`Exp_DinoSigLIP_224px_Bridge`、`Exp_SigLIP_224px_OXE_Magic_Soup`、`Exp_DinoSigLIP_224px_OXE_Magic_Soup_Plus`
- [prismatic/models/load.py](https://github.com/openvla/openvla/blob/c8f03f48af692657d3060c19588038c7220e9af9/prismatic/models/load.py) · `available_models`、`available_model_names`、`get_model_description`、`load`、`load_vla`
