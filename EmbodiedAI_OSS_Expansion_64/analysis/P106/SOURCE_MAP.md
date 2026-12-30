# P106 SAPIEN 源码导读

源码固定在 `788fd0afb009ad48558ff1e51243cb92a1573c73`。公开 wheel 使用 SAPIEN `3.0.3`，其发布标签指向 `731622eac5b140b320076c8a1b6eb4b553c3ccd4`。固定源码中的原版 Python 样例和单测直接调用该发行版 API。检出入口和教学使用范围见 [原有索引](SOURCE_INDEX.md) · [17 个 Git 对象](../../runs/W51/P106/20261230T071112Z-build.aVmb8V/source-blobs.json) · [官方发布](https://github.com/haosulab/SAPIEN/releases/tag/3.0.3)

| 阶段 | 文件和入口 | 可观察状态 |
| --- | --- | --- |
| 场景与时间 | `Scene.__init__`、`Scene.step`、`Scene.update_render` | 缺省同时创建 `PhysxCpuSystem` 与 `RenderSystem`。显式传入 CPU 系统可单独执行物理步。 [scene.py](https://github.com/haosulab/SAPIEN/blob/788fd0afb009ad48558ff1e51243cb92a1573c73/python/py_package/wrapper/scene.py) |
| 刚体和碰撞 | `ActorBuilder.build`、`PhysxCpuSystem.get_contacts` | 碰撞形状附加到刚体部件，渲染部件另由外形记录创建。用物理步后的位姿与接触判断是否落地。 [actor_builder.py](https://github.com/haosulab/SAPIEN/blob/788fd0afb009ad48558ff1e51243cb92a1573c73/python/py_package/wrapper/actor_builder.py) |
| 关节控制 | `ArticulationBuilder`、`LinkBuilder.set_joint_properties` | 关节父子变换决定轴向，`qpos` 是关节坐标。限位与驱动属于不同的约束。 [articulation_builder.py](https://github.com/haosulab/SAPIEN/blob/788fd0afb009ad48558ff1e51243cb92a1573c73/python/py_package/wrapper/articulation_builder.py) |
| 观测 | `Scene.add_camera`、`RenderCameraComponent.take_picture` | 先同步场景再取 `Color` 和 `Position`，把图形相机位置转换为世界点或光学相机深度。 [offscreen.py](https://github.com/haosulab/SAPIEN/blob/788fd0afb009ad48558ff1e51243cb92a1573c73/python/py_package/example/offscreen.py) |
| 上游回归 | `TestSystem`、`TestMaterial` | 使用无网格场景验证接触、射线、状态打包、物理配置和材料参数。 [test_system.py](https://github.com/haosulab/SAPIEN/blob/788fd0afb009ad48558ff1e51243cb92a1573c73/unittest/test_physx/test_system.py) · [test_material.py](https://github.com/haosulab/SAPIEN/blob/788fd0afb009ad48558ff1e51243cb92a1573c73/unittest/test_physx/test_material.py) |

学习时先读场景的两个系统，再沿滑轨样例核对坐标系的 X 轴、关节目标与物体位姿，最后用相机外参与已知几何对照像素深度。 [课程样例](../../labs/P106/simulate-slider.py)
