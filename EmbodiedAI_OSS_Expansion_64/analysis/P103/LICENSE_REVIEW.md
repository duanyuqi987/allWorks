# P103 许可与复现边界

Gazebo Sim 上游根许可证为 Apache-2.0。`diff_drive.sdf` 世界的地面和小车以 SDF 基本几何体描述，课程运行直接读取随包文件。复现代码使用课程自建的消息断言，运行输入无训练权重、机器人硬件数据与外部模型。 [源码许可证](https://github.com/gazebosim/gz-sim/blob/1f03fd8b5c61b68361dd5a8ea42532873eae810a/LICENSE) [世界源文件](https://github.com/gazebosim/gz-sim/blob/1f03fd8b5c61b68361dd5a8ea42532873eae810a/examples/worlds/diff_drive.sdf)

镜像内的 ROS 2、`ros_gz_bridge`、物理库和系统包分别来自各自的上游。课程记录复跑命令、包版本和镜像摘要。扩展至 Fuel、第三方网格或实拍数据时，各资产随来源和许可独立核查。 [桥接项目](https://github.com/gazebosim/ros_gz)
