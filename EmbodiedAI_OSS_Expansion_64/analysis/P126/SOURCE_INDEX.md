# P126 chvmp/champ 上游源码入口

固定提交 `7f7d91724dc9cae43d5c3868821f4f8b79877d1a`，本次读取了 61 个实际检出文件。
Python 解析通过 4 个，失败 0 个。使用 Python 3.12.13。
本节是静态检查。执行官方案例、构建扩展和运行上游测试均以对应阶段的实测为准。

## 构建与环境清单

- [champ/CMakeLists.txt](https://github.com/chvmp/champ/blob/7f7d91724dc9cae43d5c3868821f4f8b79877d1a/champ/CMakeLists.txt)
- [champ/package.xml](https://github.com/chvmp/champ/blob/7f7d91724dc9cae43d5c3868821f4f8b79877d1a/champ/package.xml)
- [champ_base/CMakeLists.txt](https://github.com/chvmp/champ/blob/7f7d91724dc9cae43d5c3868821f4f8b79877d1a/champ_base/CMakeLists.txt)
- [champ_base/package.xml](https://github.com/chvmp/champ/blob/7f7d91724dc9cae43d5c3868821f4f8b79877d1a/champ_base/package.xml)
- [champ_bringup/CMakeLists.txt](https://github.com/chvmp/champ/blob/7f7d91724dc9cae43d5c3868821f4f8b79877d1a/champ_bringup/CMakeLists.txt)
- [champ_bringup/package.xml](https://github.com/chvmp/champ/blob/7f7d91724dc9cae43d5c3868821f4f8b79877d1a/champ_bringup/package.xml)
- [champ_config/CMakeLists.txt](https://github.com/chvmp/champ/blob/7f7d91724dc9cae43d5c3868821f4f8b79877d1a/champ_config/CMakeLists.txt)
- [champ_config/package.xml](https://github.com/chvmp/champ/blob/7f7d91724dc9cae43d5c3868821f4f8b79877d1a/champ_config/package.xml)
- [champ_description/CMakeLists.txt](https://github.com/chvmp/champ/blob/7f7d91724dc9cae43d5c3868821f4f8b79877d1a/champ_description/CMakeLists.txt)
- [champ_description/package.xml](https://github.com/chvmp/champ/blob/7f7d91724dc9cae43d5c3868821f4f8b79877d1a/champ_description/package.xml)
- [champ_gazebo/CMakeLists.txt](https://github.com/chvmp/champ/blob/7f7d91724dc9cae43d5c3868821f4f8b79877d1a/champ_gazebo/CMakeLists.txt)
- [champ_gazebo/package.xml](https://github.com/chvmp/champ/blob/7f7d91724dc9cae43d5c3868821f4f8b79877d1a/champ_gazebo/package.xml)
- [champ_msgs/CMakeLists.txt](https://github.com/chvmp/champ/blob/7f7d91724dc9cae43d5c3868821f4f8b79877d1a/champ_msgs/CMakeLists.txt)
- [champ_msgs/package.xml](https://github.com/chvmp/champ/blob/7f7d91724dc9cae43d5c3868821f4f8b79877d1a/champ_msgs/package.xml)

## 上游样例候选

当前检出范围内未发现。

## 上游测试候选

当前检出范围内未发现。

## 主要 Python 文件与入口符号

- [champ_bringup/scripts/joint_calibrator_relay.py](https://github.com/chvmp/champ/blob/7f7d91724dc9cae43d5c3868821f4f8b79877d1a/champ_bringup/scripts/joint_calibrator_relay.py) · `JointsCalibratorRelay`
- [champ_gazebo/scripts/imu_sensor.py](https://github.com/chvmp/champ/blob/7f7d91724dc9cae43d5c3868821f4f8b79877d1a/champ_gazebo/scripts/imu_sensor.py) · `SimPose`
- [champ_gazebo/scripts/odometry.py](https://github.com/chvmp/champ/blob/7f7d91724dc9cae43d5c3868821f4f8b79877d1a/champ_gazebo/scripts/odometry.py) · `ChampOdometry`
- [champ_gazebo/scripts/odometry_tf.py](https://github.com/chvmp/champ/blob/7f7d91724dc9cae43d5c3868821f4f8b79877d1a/champ_gazebo/scripts/odometry_tf.py) · `Odom`
