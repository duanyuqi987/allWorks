# P118 leggedrobotics/elevation_mapping_cupy 上游源码入口

固定提交 `20a8a26b67a995b43eb44c23568854d1fed82a52`，本次读取了 160 个实际检出文件。
Python 解析通过 44 个，失败 0 个。使用 Python 3.12.13。
本节是静态检查。执行官方案例、构建扩展和运行上游测试均以对应阶段的实测为准。

## 构建与环境清单

- [docs/Makefile](https://github.com/leggedrobotics/elevation_mapping_cupy/blob/20a8a26b67a995b43eb44c23568854d1fed82a52/docs/Makefile)
- [docs/requirements.txt](https://github.com/leggedrobotics/elevation_mapping_cupy/blob/20a8a26b67a995b43eb44c23568854d1fed82a52/docs/requirements.txt)
- [elevation_map_msgs/CMakeLists.txt](https://github.com/leggedrobotics/elevation_mapping_cupy/blob/20a8a26b67a995b43eb44c23568854d1fed82a52/elevation_map_msgs/CMakeLists.txt)
- [elevation_map_msgs/package.xml](https://github.com/leggedrobotics/elevation_mapping_cupy/blob/20a8a26b67a995b43eb44c23568854d1fed82a52/elevation_map_msgs/package.xml)
- [elevation_mapping_cupy/CMakeLists.txt](https://github.com/leggedrobotics/elevation_mapping_cupy/blob/20a8a26b67a995b43eb44c23568854d1fed82a52/elevation_mapping_cupy/CMakeLists.txt)
- [elevation_mapping_cupy/package.xml](https://github.com/leggedrobotics/elevation_mapping_cupy/blob/20a8a26b67a995b43eb44c23568854d1fed82a52/elevation_mapping_cupy/package.xml)
- [elevation_mapping_cupy/setup.py](https://github.com/leggedrobotics/elevation_mapping_cupy/blob/20a8a26b67a995b43eb44c23568854d1fed82a52/elevation_mapping_cupy/setup.py)
- [plane_segmentation/cgal5_catkin/CMakeLists.txt](https://github.com/leggedrobotics/elevation_mapping_cupy/blob/20a8a26b67a995b43eb44c23568854d1fed82a52/plane_segmentation/cgal5_catkin/CMakeLists.txt)
- [plane_segmentation/cgal5_catkin/package.xml](https://github.com/leggedrobotics/elevation_mapping_cupy/blob/20a8a26b67a995b43eb44c23568854d1fed82a52/plane_segmentation/cgal5_catkin/package.xml)
- [plane_segmentation/convex_plane_decomposition/CMakeLists.txt](https://github.com/leggedrobotics/elevation_mapping_cupy/blob/20a8a26b67a995b43eb44c23568854d1fed82a52/plane_segmentation/convex_plane_decomposition/CMakeLists.txt)
- [plane_segmentation/convex_plane_decomposition/package.xml](https://github.com/leggedrobotics/elevation_mapping_cupy/blob/20a8a26b67a995b43eb44c23568854d1fed82a52/plane_segmentation/convex_plane_decomposition/package.xml)
- [plane_segmentation/convex_plane_decomposition_msgs/CMakeLists.txt](https://github.com/leggedrobotics/elevation_mapping_cupy/blob/20a8a26b67a995b43eb44c23568854d1fed82a52/plane_segmentation/convex_plane_decomposition_msgs/CMakeLists.txt)
- [plane_segmentation/convex_plane_decomposition_msgs/package.xml](https://github.com/leggedrobotics/elevation_mapping_cupy/blob/20a8a26b67a995b43eb44c23568854d1fed82a52/plane_segmentation/convex_plane_decomposition_msgs/package.xml)
- [plane_segmentation/convex_plane_decomposition_ros/CMakeLists.txt](https://github.com/leggedrobotics/elevation_mapping_cupy/blob/20a8a26b67a995b43eb44c23568854d1fed82a52/plane_segmentation/convex_plane_decomposition_ros/CMakeLists.txt)

## 上游样例候选

当前检出范围内未发现。

## 上游测试候选

- [elevation_mapping_cupy/script/elevation_mapping_cupy/tests/__init__.py](https://github.com/leggedrobotics/elevation_mapping_cupy/blob/20a8a26b67a995b43eb44c23568854d1fed82a52/elevation_mapping_cupy/script/elevation_mapping_cupy/tests/__init__.py)
- [elevation_mapping_cupy/script/elevation_mapping_cupy/tests/test_elevation_mapping.py](https://github.com/leggedrobotics/elevation_mapping_cupy/blob/20a8a26b67a995b43eb44c23568854d1fed82a52/elevation_mapping_cupy/script/elevation_mapping_cupy/tests/test_elevation_mapping.py)
- [elevation_mapping_cupy/script/elevation_mapping_cupy/tests/test_parameter.py](https://github.com/leggedrobotics/elevation_mapping_cupy/blob/20a8a26b67a995b43eb44c23568854d1fed82a52/elevation_mapping_cupy/script/elevation_mapping_cupy/tests/test_parameter.py)
- [elevation_mapping_cupy/script/elevation_mapping_cupy/tests/test_plugins.py](https://github.com/leggedrobotics/elevation_mapping_cupy/blob/20a8a26b67a995b43eb44c23568854d1fed82a52/elevation_mapping_cupy/script/elevation_mapping_cupy/tests/test_plugins.py)
- [elevation_mapping_cupy/script/elevation_mapping_cupy/tests/test_semantic_kernels.py](https://github.com/leggedrobotics/elevation_mapping_cupy/blob/20a8a26b67a995b43eb44c23568854d1fed82a52/elevation_mapping_cupy/script/elevation_mapping_cupy/tests/test_semantic_kernels.py)
- [elevation_mapping_cupy/script/elevation_mapping_cupy/tests/test_semantic_map.py](https://github.com/leggedrobotics/elevation_mapping_cupy/blob/20a8a26b67a995b43eb44c23568854d1fed82a52/elevation_mapping_cupy/script/elevation_mapping_cupy/tests/test_semantic_map.py)
- [plane_segmentation/convex_plane_decomposition/test/testConvexApproximation.cpp](https://github.com/leggedrobotics/elevation_mapping_cupy/blob/20a8a26b67a995b43eb44c23568854d1fed82a52/plane_segmentation/convex_plane_decomposition/test/testConvexApproximation.cpp)
- [plane_segmentation/convex_plane_decomposition/test/testPipeline.cpp](https://github.com/leggedrobotics/elevation_mapping_cupy/blob/20a8a26b67a995b43eb44c23568854d1fed82a52/plane_segmentation/convex_plane_decomposition/test/testPipeline.cpp)
- [plane_segmentation/convex_plane_decomposition/test/testPlanarRegion.cpp](https://github.com/leggedrobotics/elevation_mapping_cupy/blob/20a8a26b67a995b43eb44c23568854d1fed82a52/plane_segmentation/convex_plane_decomposition/test/testPlanarRegion.cpp)
- [plane_segmentation/convex_plane_decomposition/test/testRegionGrowing.cpp](https://github.com/leggedrobotics/elevation_mapping_cupy/blob/20a8a26b67a995b43eb44c23568854d1fed82a52/plane_segmentation/convex_plane_decomposition/test/testRegionGrowing.cpp)
- [plane_segmentation/convex_plane_decomposition/test/testUpsampling.cpp](https://github.com/leggedrobotics/elevation_mapping_cupy/blob/20a8a26b67a995b43eb44c23568854d1fed82a52/plane_segmentation/convex_plane_decomposition/test/testUpsampling.cpp)
- [plane_segmentation/convex_plane_decomposition_ros/test/TestShapeGrowing.cpp](https://github.com/leggedrobotics/elevation_mapping_cupy/blob/20a8a26b67a995b43eb44c23568854d1fed82a52/plane_segmentation/convex_plane_decomposition_ros/test/TestShapeGrowing.cpp)

## 主要 Python 文件与入口符号

- [sensor_processing/debug_publisher/image_debug_node.py](https://github.com/leggedrobotics/elevation_mapping_cupy/blob/20a8a26b67a995b43eb44c23568854d1fed82a52/sensor_processing/debug_publisher/image_debug_node.py) · `ImageDebugNode`
- [elevation_mapping_cupy/script/elevation_mapping_cupy/elevation_mapping.py](https://github.com/leggedrobotics/elevation_mapping_cupy/blob/20a8a26b67a995b43eb44c23568854d1fed82a52/elevation_mapping_cupy/script/elevation_mapping_cupy/elevation_mapping.py) · `ElevationMap`
- [elevation_mapping_cupy/script/elevation_mapping_cupy/elevation_mapping_ros.py](https://github.com/leggedrobotics/elevation_mapping_cupy/blob/20a8a26b67a995b43eb44c23568854d1fed82a52/elevation_mapping_cupy/script/elevation_mapping_cupy/elevation_mapping_ros.py) · `ElevationMapWrapper`
- [elevation_mapping_cupy/script/elevation_mapping_cupy/map_initializer.py](https://github.com/leggedrobotics/elevation_mapping_cupy/blob/20a8a26b67a995b43eb44c23568854d1fed82a52/elevation_mapping_cupy/script/elevation_mapping_cupy/map_initializer.py) · `MapInitializer`
- [elevation_mapping_cupy/script/elevation_mapping_cupy/parameter.py](https://github.com/leggedrobotics/elevation_mapping_cupy/blob/20a8a26b67a995b43eb44c23568854d1fed82a52/elevation_mapping_cupy/script/elevation_mapping_cupy/parameter.py) · `Parameter`
- [elevation_mapping_cupy/script/elevation_mapping_cupy/semantic_map.py](https://github.com/leggedrobotics/elevation_mapping_cupy/blob/20a8a26b67a995b43eb44c23568854d1fed82a52/elevation_mapping_cupy/script/elevation_mapping_cupy/semantic_map.py) · `SemanticMap`
- [elevation_mapping_cupy/script/elevation_mapping_cupy/traversability_filter.py](https://github.com/leggedrobotics/elevation_mapping_cupy/blob/20a8a26b67a995b43eb44c23568854d1fed82a52/elevation_mapping_cupy/script/elevation_mapping_cupy/traversability_filter.py) · `get_filter_torch`、`get_filter_chainer`
- [elevation_mapping_cupy/script/elevation_mapping_cupy/traversability_polygon.py](https://github.com/leggedrobotics/elevation_mapping_cupy/blob/20a8a26b67a995b43eb44c23568854d1fed82a52/elevation_mapping_cupy/script/elevation_mapping_cupy/traversability_polygon.py) · `get_masked_traversability`、`is_traversable`、`calculate_area`、`calculate_untraversable_polygon`、`transform_to_map_position`、`transform_to_map_index`
- [elevation_mapping_cupy/script/elevation_mapping_cupy/fusion/fusion_manager.py](https://github.com/leggedrobotics/elevation_mapping_cupy/blob/20a8a26b67a995b43eb44c23568854d1fed82a52/elevation_mapping_cupy/script/elevation_mapping_cupy/fusion/fusion_manager.py) · `FusionBase`、`FusionManager`
- [elevation_mapping_cupy/script/elevation_mapping_cupy/fusion/image_color.py](https://github.com/leggedrobotics/elevation_mapping_cupy/blob/20a8a26b67a995b43eb44c23568854d1fed82a52/elevation_mapping_cupy/script/elevation_mapping_cupy/fusion/image_color.py) · `color_correspondences_to_map_kernel`、`ImageColor`
- [elevation_mapping_cupy/script/elevation_mapping_cupy/fusion/image_exponential.py](https://github.com/leggedrobotics/elevation_mapping_cupy/blob/20a8a26b67a995b43eb44c23568854d1fed82a52/elevation_mapping_cupy/script/elevation_mapping_cupy/fusion/image_exponential.py) · `exponential_correspondences_to_map_kernel`、`ImageExponential`
- [elevation_mapping_cupy/script/elevation_mapping_cupy/fusion/pointcloud_average.py](https://github.com/leggedrobotics/elevation_mapping_cupy/blob/20a8a26b67a995b43eb44c23568854d1fed82a52/elevation_mapping_cupy/script/elevation_mapping_cupy/fusion/pointcloud_average.py) · `sum_kernel`、`average_kernel`、`Average`
