# P045 ORB-SLAM3 源码学习记录

课程锁定提交 `4452a3c4ab75b1cde34e5505a36ec3f9edcdc4c4`。本轮读原版 RGB-D TUM 示例的图像和位姿链路。 [上游示例](https://github.com/UZ-SLAMLab/ORB_SLAM3/blob/4452a3c4ab75b1cde34e5505a36ec3f9edcdc4c4/Examples/RGB-D/rgbd_tum.cc#L33)

1. `rgbd_tum` 检查命令行参数和图像对数量，从四列文本读取时间戳、颜色和深度图路径，并逐帧调用 `System::TrackRGBD`。 [命令行与关联表](https://github.com/UZ-SLAMLab/ORB_SLAM3/blob/4452a3c4ab75b1cde34e5505a36ec3f9edcdc4c4/Examples/RGB-D/rgbd_tum.cc#L33) · [RGB-D API](https://github.com/UZ-SLAMLab/ORB_SLAM3/blob/4452a3c4ab75b1cde34e5505a36ec3f9edcdc4c4/src/System.cc#L328)
2. `Tracking::GrabImageRGBD` 用标定文件的倒数缩放系数把深度转换为浮点米。具体 Freiburg 1 配置原始深度值除以 5000。跟踪器提取 ORB 特征，在首次有效帧利用 RGB-D 深度初始化地图。 [深度变换](https://github.com/UZ-SLAMLab/ORB_SLAM3/blob/4452a3c4ab75b1cde34e5505a36ec3f9edcdc4c4/src/Tracking.cc#L1520) · [初始化](https://github.com/UZ-SLAMLab/ORB_SLAM3/blob/4452a3c4ab75b1cde34e5505a36ec3f9edcdc4c4/src/Tracking.cc#L2335)
3. `System::SaveTrajectoryTUM` 以首帧为基准，恢复跟踪帧和参考关键帧间的关系，并输出时间戳、平移和四元数。课程用实测的 `camera-to-world` 轨迹对参考轨迹做刚体对齐，计算 ATE 与 1 秒间隔的平移 RPE。 [轨迹输出](https://github.com/UZ-SLAMLab/ORB_SLAM3/blob/4452a3c4ab75b1cde34e5505a36ec3f9edcdc4c4/src/System.cc#L569) · [统计实现](trajectory.py)

自动化覆盖官方示例的少参数拒绝、实拍 RGB-D 数据配对及轨迹有限值、覆盖率和误差统计。C++17 的编译兼容和无显示器入口均作用于课程局部构建副本。 [复跑入口](verify.sh)
