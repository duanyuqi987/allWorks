# P047 Open3D 源码学习记录

上游版本 v0.19.0，提交 1e7b17438687a0b0c1e5a7187321ac7044afe275，源码许可证为 MIT。

1. 官方案例通过 DemoICPPointClouds 解析公开数据包，读取前两帧 PCD，固定初始 source→target 齐次矩阵和 0.02 的最大对应距离。两个 ICP 分支分别实例化点到点和点到面估计器。[例程入口](https://github.com/isl-org/Open3D/blob/1e7b17438687a0b0c1e5a7187321ac7044afe275/examples/python/pipelines/icp_registration.py#L45) · [数据描述符](https://github.com/isl-org/Open3D/blob/1e7b17438687a0b0c1e5a7187321ac7044afe275/cpp/open3d/data/dataset/DemoICPPointClouds.cpp#L17)
2. RegistrationICP 把目标点云构造成 KD 树，用初始矩阵变换源点云，交替搜索阈值内最近邻和估计增量。累计变换以 update 左乘，适用于列向量；相邻两次的 fitness 与 RMSE 变化都小于各自阈值时结束。[配准循环](https://github.com/isl-org/Open3D/blob/1e7b17438687a0b0c1e5a7187321ac7044afe275/cpp/open3d/pipelines/registration/Registration.cpp#L108)
3. 点到面估计用目标法向约束残差，输入须有目标法向且几何能约束位姿。这个版本把 fitness 实现为有效对应数除以源点数，便于在同一输入顺序下比较。空对应集把 fitness 与 RMSE 都置零，所以单独看到低 RMSE 无法判定收敛。[估计器](https://github.com/isl-org/Open3D/blob/1e7b17438687a0b0c1e5a7187321ac7044afe275/cpp/open3d/pipelines/registration/TransformationEstimation.cpp#L79) · [指标与空集](https://github.com/isl-org/Open3D/blob/1e7b17438687a0b0c1e5a7187321ac7044afe275/cpp/open3d/pipelines/registration/Registration.cpp#L58)
4. 上游 test_evaluate_registration 用相同夹具对照张量与 legacy 两条接口，检查 fitness 和 RMSE 数值一致。课程用已知平移回归 source→target 方向，将缺失文件触发的空点云当作输入异常。[上游测试](https://github.com/isl-org/Open3D/blob/1e7b17438687a0b0c1e5a7187321ac7044afe275/python/test/t/registration/test_registration.py#L103)
