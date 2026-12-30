# P129 SpotMini Mini 源码分析

固定分支 `spot` 的提交 `c7e4905be176c63fa0e68a09c177b937e916fa60`。验证使用 P105 已校验的 PyBullet 3.2.7 与 NumPy，运行在 DIRECT CPU 模式。 `Spot.Reset` 载入项目自带 `spot.urdf`，建立 12 路电机与 4 个足端的映射。每个 `Step` 执行动作映射、Bullet 时间推进和关节观察。 [机器人仿真入口](https://github.com/OpenQuadruped/spot_mini_mini/blob/c7e4905be176c63fa0e68a09c177b937e916fa60/spotmicro/spot.py)

原版 URDF 用 ROS `package://mini_ros/` 寻址网格。课程运行器在自己的运行目录写入仅替换网格位置的 URDF，网格和关节定义来自同一个固定 Git 提交。 [模型定义](https://github.com/OpenQuadruped/spot_mini_mini/blob/c7e4905be176c63fa0e68a09c177b937e916fa60/spotmicro/util/pybullet_data/assets/urdf/spot.urdf)
