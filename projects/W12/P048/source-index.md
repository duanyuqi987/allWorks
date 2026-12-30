# P048 上游源码索引

课程周次 W12。真实提交为 5bd2d73da901ce0ba279c997a4c1f9f632b9309c，Git 树有 950 条文件或子模块记录。

[固定提交](https://github.com/nvidia-isaac/nvblox/tree/5bd2d73da901ce0ba279c997a4c1f9f632b9309c) · [课程阅读要求](../../../inputs/EmbodiedAI_95_Labs_48Weeks/weeks/W12/P048_nvblox/SOURCE_MAP.md)

以下入口来自该提交的文件树。调用链、可运行用例与测试结果见各项目验收记录。

## 课程提及路径

此索引未识别到匹配文件。

## 依赖与许可证

- [CMakeLists.txt](https://github.com/nvidia-isaac/nvblox/blob/5bd2d73da901ce0ba279c997a4c1f9f632b9309c/CMakeLists.txt)
- [LICENSE.md](https://github.com/nvidia-isaac/nvblox/blob/5bd2d73da901ce0ba279c997a4c1f9f632b9309c/LICENSE.md)
- [README.md](https://github.com/nvidia-isaac/nvblox/blob/5bd2d73da901ce0ba279c997a4c1f9f632b9309c/README.md)

本类识别 3 条。

## 官方示例线索

- [nvblox/examples/src/esdf_query.cu](https://github.com/nvidia-isaac/nvblox/blob/5bd2d73da901ce0ba279c997a4c1f9f632b9309c/nvblox/examples/src/esdf_query.cu)
- [nvblox/examples/src/load_map_and_mesh.cpp](https://github.com/nvidia-isaac/nvblox/blob/5bd2d73da901ce0ba279c997a4c1f9f632b9309c/nvblox/examples/src/load_map_and_mesh.cpp)
- [nvblox_torch/nvblox_torch/examples/__init__.py](https://github.com/nvidia-isaac/nvblox/blob/5bd2d73da901ce0ba279c997a4c1f9f632b9309c/nvblox_torch/nvblox_torch/examples/__init__.py)
- [nvblox_torch/nvblox_torch/examples/esdf/esdf.py](https://github.com/nvidia-isaac/nvblox/blob/5bd2d73da901ce0ba279c997a4c1f9f632b9309c/nvblox_torch/nvblox_torch/examples/esdf/esdf.py)
- [nvblox_torch/nvblox_torch/examples/gradients/__init__.py](https://github.com/nvidia-isaac/nvblox/blob/5bd2d73da901ce0ba279c997a4c1f9f632b9309c/nvblox_torch/nvblox_torch/examples/gradients/__init__.py)
- [nvblox_torch/nvblox_torch/examples/gradients/trajectory_optimization_example.py](https://github.com/nvidia-isaac/nvblox/blob/5bd2d73da901ce0ba279c997a4c1f9f632b9309c/nvblox_torch/nvblox_torch/examples/gradients/trajectory_optimization_example.py)
- [nvblox_torch/nvblox_torch/examples/realsense/realsense_dataloader.py](https://github.com/nvidia-isaac/nvblox/blob/5bd2d73da901ce0ba279c997a4c1f9f632b9309c/nvblox_torch/nvblox_torch/examples/realsense/realsense_dataloader.py)
- [nvblox_torch/nvblox_torch/examples/realsense/realsense_utils.py](https://github.com/nvidia-isaac/nvblox/blob/5bd2d73da901ce0ba279c997a4c1f9f632b9309c/nvblox_torch/nvblox_torch/examples/realsense/realsense_utils.py)
- [nvblox_torch/nvblox_torch/examples/realsense/run_realsense_mapper.py](https://github.com/nvidia-isaac/nvblox/blob/5bd2d73da901ce0ba279c997a4c1f9f632b9309c/nvblox_torch/nvblox_torch/examples/realsense/run_realsense_mapper.py)
- [nvblox_torch/nvblox_torch/examples/realsense/visualizer.py](https://github.com/nvidia-isaac/nvblox/blob/5bd2d73da901ce0ba279c997a4c1f9f632b9309c/nvblox_torch/nvblox_torch/examples/realsense/visualizer.py)
- [nvblox_torch/nvblox_torch/examples/realsense/vslam_utils.py](https://github.com/nvidia-isaac/nvblox/blob/5bd2d73da901ce0ba279c997a4c1f9f632b9309c/nvblox_torch/nvblox_torch/examples/realsense/vslam_utils.py)
- [nvblox_torch/nvblox_torch/examples/reconstruction/__init__.py](https://github.com/nvidia-isaac/nvblox/blob/5bd2d73da901ce0ba279c997a4c1f9f632b9309c/nvblox_torch/nvblox_torch/examples/reconstruction/__init__.py)

本类识别 19 条。

## 测试与持续集成线索

- [.github/workflows/gh-pages.yml](https://github.com/nvidia-isaac/nvblox/blob/5bd2d73da901ce0ba279c997a4c1f9f632b9309c/.github/workflows/gh-pages.yml)
- [.github/workflows/premerge.yml](https://github.com/nvidia-isaac/nvblox/blob/5bd2d73da901ce0ba279c997a4c1f9f632b9309c/.github/workflows/premerge.yml)
- [executables/tests/check_default_stream_utilization.sh](https://github.com/nvidia-isaac/nvblox/blob/5bd2d73da901ce0ba279c997a4c1f9f632b9309c/executables/tests/check_default_stream_utilization.sh)
- [executables/tests/run_memcpy_on_default_cuda_stream.cpp](https://github.com/nvidia-isaac/nvblox/blob/5bd2d73da901ce0ba279c997a4c1f9f632b9309c/executables/tests/run_memcpy_on_default_cuda_stream.cpp)
- [executables/tests/test_3dmatch.cpp](https://github.com/nvidia-isaac/nvblox/blob/5bd2d73da901ce0ba279c997a4c1f9f632b9309c/executables/tests/test_3dmatch.cpp)
- [executables/tests/test_fuser.cpp](https://github.com/nvidia-isaac/nvblox/blob/5bd2d73da901ce0ba279c997a4c1f9f632b9309c/executables/tests/test_fuser.cpp)
- [executables/tests/test_lidar_motion_compensation.cu](https://github.com/nvidia-isaac/nvblox/blob/5bd2d73da901ce0ba279c997a4c1f9f632b9309c/executables/tests/test_lidar_motion_compensation.cu)
- [executables/tests/test_lidarply.cpp](https://github.com/nvidia-isaac/nvblox/blob/5bd2d73da901ce0ba279c997a4c1f9f632b9309c/executables/tests/test_lidarply.cpp)
- [executables/tests/test_replica.cpp](https://github.com/nvidia-isaac/nvblox/blob/5bd2d73da901ce0ba279c997a4c1f9f632b9309c/executables/tests/test_replica.cpp)
- [nvblox/tests/regression_test_query_after_clear.cu](https://github.com/nvidia-isaac/nvblox/blob/5bd2d73da901ce0ba279c997a4c1f9f632b9309c/nvblox/tests/regression_test_query_after_clear.cu)
- [nvblox/tests/test_3d_interpolation.cpp](https://github.com/nvidia-isaac/nvblox/blob/5bd2d73da901ce0ba279c997a4c1f9f632b9309c/nvblox/tests/test_3d_interpolation.cpp)
- [nvblox/tests/test_appearance_integrator_with_depth.cpp](https://github.com/nvidia-isaac/nvblox/blob/5bd2d73da901ce0ba279c997a4c1f9f632b9309c/nvblox/tests/test_appearance_integrator_with_depth.cpp)

本类识别 196 条。
