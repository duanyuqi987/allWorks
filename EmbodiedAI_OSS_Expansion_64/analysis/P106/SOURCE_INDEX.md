# P106 haosulab/SAPIEN 上游源码入口

固定提交 `788fd0afb009ad48558ff1e51243cb92a1573c73`，本次读取了 160 个实际检出文件。
Python 解析通过 3 个，失败 0 个。使用 Python 3.12.13。
本节是静态检查。执行官方案例、构建扩展和运行上游测试均以对应阶段的实测为准。

## 构建与环境清单

- [CMakeLists.txt](https://github.com/haosulab/SAPIEN/blob/788fd0afb009ad48558ff1e51243cb92a1573c73/CMakeLists.txt)
- [docs/Makefile](https://github.com/haosulab/SAPIEN/blob/788fd0afb009ad48558ff1e51243cb92a1573c73/docs/Makefile)
- [pinocchio/CMakeLists.txt](https://github.com/haosulab/SAPIEN/blob/788fd0afb009ad48558ff1e51243cb92a1573c73/pinocchio/CMakeLists.txt)
- [python/CMakeLists.txt](https://github.com/haosulab/SAPIEN/blob/788fd0afb009ad48558ff1e51243cb92a1573c73/python/CMakeLists.txt)

## 上游样例候选

当前检出范围内未发现。

## 上游测试候选

- [test/math.cpp](https://github.com/haosulab/SAPIEN/blob/788fd0afb009ad48558ff1e51243cb92a1573c73/test/math.cpp)
- [test/physx/articulation_link_component.cpp](https://github.com/haosulab/SAPIEN/blob/788fd0afb009ad48558ff1e51243cb92a1573c73/test/physx/articulation_link_component.cpp)
- [test/physx/collision_shape.cpp](https://github.com/haosulab/SAPIEN/blob/788fd0afb009ad48558ff1e51243cb92a1573c73/test/physx/collision_shape.cpp)
- [test/physx/material.cpp](https://github.com/haosulab/SAPIEN/blob/788fd0afb009ad48558ff1e51243cb92a1573c73/test/physx/material.cpp)
- [test/physx/mesh.cpp](https://github.com/haosulab/SAPIEN/blob/788fd0afb009ad48558ff1e51243cb92a1573c73/test/physx/mesh.cpp)
- [test/physx/mesh_manager.cpp](https://github.com/haosulab/SAPIEN/blob/788fd0afb009ad48558ff1e51243cb92a1573c73/test/physx/mesh_manager.cpp)
- [test/physx/physx_system.cpp](https://github.com/haosulab/SAPIEN/blob/788fd0afb009ad48558ff1e51243cb92a1573c73/test/physx/physx_system.cpp)
- [test/physx/rigid_component.cpp](https://github.com/haosulab/SAPIEN/blob/788fd0afb009ad48558ff1e51243cb92a1573c73/test/physx/rigid_component.cpp)
- [test/sapien_renderer/material.cpp](https://github.com/haosulab/SAPIEN/blob/788fd0afb009ad48558ff1e51243cb92a1573c73/test/sapien_renderer/material.cpp)
- [test/sapien_renderer/texture.cpp](https://github.com/haosulab/SAPIEN/blob/788fd0afb009ad48558ff1e51243cb92a1573c73/test/sapien_renderer/texture.cpp)

## 主要 Python 文件与入口符号

- [scripts/apply_license/apply_license.py](https://github.com/haosulab/SAPIEN/blob/788fd0afb009ad48558ff1e51243cb92a1573c73/scripts/apply_license/apply_license.py) · `load_config`、`get_comment_style`、`generate_header`、`has_existing_header`、`has_copyright`、`has_hillbot_line`
