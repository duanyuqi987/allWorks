# P017 上游源码索引

课程周次 W14。真实提交为 9ac1da9d12192428ccf6f27a22f057e5aa812655，Git 树有 4506 条文件或子模块记录。

[固定提交](https://github.com/isaac-sim/IsaacLab/tree/9ac1da9d12192428ccf6f27a22f057e5aa812655) · [课程阅读要求](../../../inputs/EmbodiedAI_95_Labs_48Weeks/weeks/W14/P017_isaaclab/SOURCE_MAP.md)

以下入口来自该提交的文件树。调用链、可运行用例与测试结果见各项目验收记录。

## 课程提及路径

- [source/isaaclab/pyproject.toml](https://github.com/isaac-sim/IsaacLab/blob/9ac1da9d12192428ccf6f27a22f057e5aa812655/source/isaaclab/pyproject.toml)
- [source/isaaclab_tasks/pyproject.toml](https://github.com/isaac-sim/IsaacLab/blob/9ac1da9d12192428ccf6f27a22f057e5aa812655/source/isaaclab_tasks/pyproject.toml)
- [source/isaaclab/changelog.d/.gitkeep](https://github.com/isaac-sim/IsaacLab/blob/9ac1da9d12192428ccf6f27a22f057e5aa812655/source/isaaclab/changelog.d/.gitkeep)
- [source/isaaclab/changelog.d/fix-max-episode-length-rounding.fixed.rst](https://github.com/isaac-sim/IsaacLab/blob/9ac1da9d12192428ccf6f27a22f057e5aa812655/source/isaaclab/changelog.d/fix-max-episode-length-rounding.fixed.rst)
- [source/isaaclab/changelog.d/remove-isaacsim-docker-base.fixed.rst](https://github.com/isaac-sim/IsaacLab/blob/9ac1da9d12192428ccf6f27a22f057e5aa812655/source/isaaclab/changelog.d/remove-isaacsim-docker-base.fixed.rst)
- [source/isaaclab/changelog.d/remove-isaacsim-docker-base.major](https://github.com/isaac-sim/IsaacLab/blob/9ac1da9d12192428ccf6f27a22f057e5aa812655/source/isaaclab/changelog.d/remove-isaacsim-docker-base.major)
- [source/isaaclab/changelog.d/remove-isaacsim-docker-base.removed.rst](https://github.com/isaac-sim/IsaacLab/blob/9ac1da9d12192428ccf6f27a22f057e5aa812655/source/isaaclab/changelog.d/remove-isaacsim-docker-base.removed.rst)
- [source/isaaclab/docs/CHANGELOG.rst](https://github.com/isaac-sim/IsaacLab/blob/9ac1da9d12192428ccf6f27a22f057e5aa812655/source/isaaclab/docs/CHANGELOG.rst)
- [source/isaaclab/docs/README.md](https://github.com/isaac-sim/IsaacLab/blob/9ac1da9d12192428ccf6f27a22f057e5aa812655/source/isaaclab/docs/README.md)
- [source/isaaclab/isaaclab/__init__.py](https://github.com/isaac-sim/IsaacLab/blob/9ac1da9d12192428ccf6f27a22f057e5aa812655/source/isaaclab/isaaclab/__init__.py)
- [source/isaaclab/isaaclab/__main__.py](https://github.com/isaac-sim/IsaacLab/blob/9ac1da9d12192428ccf6f27a22f057e5aa812655/source/isaaclab/isaaclab/__main__.py)
- [source/isaaclab/isaaclab/paths.py](https://github.com/isaac-sim/IsaacLab/blob/9ac1da9d12192428ccf6f27a22f057e5aa812655/source/isaaclab/isaaclab/paths.py)

本类识别 1810 条。

## 依赖与许可证

- [LICENSE](https://github.com/isaac-sim/IsaacLab/blob/9ac1da9d12192428ccf6f27a22f057e5aa812655/LICENSE)
- [LICENSE-mimic](https://github.com/isaac-sim/IsaacLab/blob/9ac1da9d12192428ccf6f27a22f057e5aa812655/LICENSE-mimic)
- [pyproject.toml](https://github.com/isaac-sim/IsaacLab/blob/9ac1da9d12192428ccf6f27a22f057e5aa812655/pyproject.toml)
- [README.md](https://github.com/isaac-sim/IsaacLab/blob/9ac1da9d12192428ccf6f27a22f057e5aa812655/README.md)

本类识别 4 条。

## 官方示例线索

- [examples/_rizon_sharpa_teapot_coupler.py](https://github.com/isaac-sim/IsaacLab/blob/9ac1da9d12192428ccf6f27a22f057e5aa812655/examples/_rizon_sharpa_teapot_coupler.py)
- [examples/bin_packing.py](https://github.com/isaac-sim/IsaacLab/blob/9ac1da9d12192428ccf6f27a22f057e5aa812655/examples/bin_packing.py)
- [examples/cables.py](https://github.com/isaac-sim/IsaacLab/blob/9ac1da9d12192428ccf6f27a22f057e5aa812655/examples/cables.py)
- [examples/deformables.py](https://github.com/isaac-sim/IsaacLab/blob/9ac1da9d12192428ccf6f27a22f057e5aa812655/examples/deformables.py)
- [examples/g1_terrain.py](https://github.com/isaac-sim/IsaacLab/blob/9ac1da9d12192428ccf6f27a22f057e5aa812655/examples/g1_terrain.py)
- [examples/haply_teleoperation.py](https://github.com/isaac-sim/IsaacLab/blob/9ac1da9d12192428ccf6f27a22f057e5aa812655/examples/haply_teleoperation.py)
- [examples/heterogeneous_scene.py](https://github.com/isaac-sim/IsaacLab/blob/9ac1da9d12192428ccf6f27a22f057e5aa812655/examples/heterogeneous_scene.py)
- [examples/markers.py](https://github.com/isaac-sim/IsaacLab/blob/9ac1da9d12192428ccf6f27a22f057e5aa812655/examples/markers.py)
- [examples/multi_asset.py](https://github.com/isaac-sim/IsaacLab/blob/9ac1da9d12192428ccf6f27a22f057e5aa812655/examples/multi_asset.py)
- [examples/newton_viewer_dominoes.py](https://github.com/isaac-sim/IsaacLab/blob/9ac1da9d12192428ccf6f27a22f057e5aa812655/examples/newton_viewer_dominoes.py)
- [examples/procedural_terrain.py](https://github.com/isaac-sim/IsaacLab/blob/9ac1da9d12192428ccf6f27a22f057e5aa812655/examples/procedural_terrain.py)
- [examples/rizon_sharpa_teapot.py](https://github.com/isaac-sim/IsaacLab/blob/9ac1da9d12192428ccf6f27a22f057e5aa812655/examples/rizon_sharpa_teapot.py)

本类识别 68 条。

## 测试与持续集成线索

- [.github/workflows/arm-ci.yml](https://github.com/isaac-sim/IsaacLab/blob/9ac1da9d12192428ccf6f27a22f057e5aa812655/.github/workflows/arm-ci.yml)
- [.github/workflows/backport-release-3.0.yml](https://github.com/isaac-sim/IsaacLab/blob/9ac1da9d12192428ccf6f27a22f057e5aa812655/.github/workflows/backport-release-3.0.yml)
- [.github/workflows/base-docker.yml](https://github.com/isaac-sim/IsaacLab/blob/9ac1da9d12192428ccf6f27a22f057e5aa812655/.github/workflows/base-docker.yml)
- [.github/workflows/build.yaml](https://github.com/isaac-sim/IsaacLab/blob/9ac1da9d12192428ccf6f27a22f057e5aa812655/.github/workflows/build.yaml)
- [.github/workflows/changelog-check.yml](https://github.com/isaac-sim/IsaacLab/blob/9ac1da9d12192428ccf6f27a22f057e5aa812655/.github/workflows/changelog-check.yml)
- [.github/workflows/check-links.yml](https://github.com/isaac-sim/IsaacLab/blob/9ac1da9d12192428ccf6f27a22f057e5aa812655/.github/workflows/check-links.yml)
- [.github/workflows/config.yaml](https://github.com/isaac-sim/IsaacLab/blob/9ac1da9d12192428ccf6f27a22f057e5aa812655/.github/workflows/config.yaml)
- [.github/workflows/docs.yaml](https://github.com/isaac-sim/IsaacLab/blob/9ac1da9d12192428ccf6f27a22f057e5aa812655/.github/workflows/docs.yaml)
- [.github/workflows/labeler.yml](https://github.com/isaac-sim/IsaacLab/blob/9ac1da9d12192428ccf6f27a22f057e5aa812655/.github/workflows/labeler.yml)
- [.github/workflows/license-check.yaml](https://github.com/isaac-sim/IsaacLab/blob/9ac1da9d12192428ccf6f27a22f057e5aa812655/.github/workflows/license-check.yaml)
- [.github/workflows/license-exceptions.json](https://github.com/isaac-sim/IsaacLab/blob/9ac1da9d12192428ccf6f27a22f057e5aa812655/.github/workflows/license-exceptions.json)
- [.github/workflows/nightly-changelog.yml](https://github.com/isaac-sim/IsaacLab/blob/9ac1da9d12192428ccf6f27a22f057e5aa812655/.github/workflows/nightly-changelog.yml)

本类识别 618 条。
