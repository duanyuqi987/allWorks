# P048 nvblox 源码学习记录

源码锁定在 `5bd2d73da901ce0ba279c997a4c1f9f632b9309c`。

1. Mapper 接收以米为单位的浮点深度、相机内参及传感器坐标到体素层坐标的变换。掩膜外像素在 TSDF 路径可以清前方自由空间，且不融合该像素的表面。 [nvblox/include/nvblox/mapper/mapper.h:148](https://github.com/nvidia-isaac/nvblox/blob/5bd2d73da901ce0ba279c997a4c1f9f632b9309c/nvblox/include/nvblox/mapper/mapper.h#L148)
2. 入口根据映射模式分流到 TSDF 或 occupancy，实施处理后更新脏块与 GPU 视图。上层可用同一系列的更新方法导出距离场。 [nvblox/include/nvblox/mapper/internal/impl/mapper_impl.h:30](https://github.com/nvidia-isaac/nvblox/blob/5bd2d73da901ce0ba279c997a4c1f9f632b9309c/nvblox/include/nvblox/mapper/internal/impl/mapper_impl.h#L30)
3. 上游 MapperTest 使用同一平面的有掩膜深度图进行融合，检查开放区域和掩膜区域的体素结果。另一测试在增量深度融合后调用 updateEsdf。 [nvblox/tests/test_mapper.cpp:127](https://github.com/nvidia-isaac/nvblox/blob/5bd2d73da901ce0ba279c997a4c1f9f632b9309c/nvblox/tests/test_mapper.cpp#L127)

工作站驱动恢复后已通过有掩膜深度融合、ESDF 补齐和合成平面、球体的 GPU 验证。体素数量及误差见复现记录。
