# P015 EGO-Planner-Swarm 源码分析

本机 ROS Humble 使用上游 `ros2_version` 分支的 `23a8d5a191711dd65633df689bd00f55d4dea8f9`。原始 ROS 1 快照仍可按 `checkout-initial.json` 查阅。

1. 单机 launch 根据 `use_mockamap` 选择两个上游合成地图生成器之一，再把规划参数、轨迹服务与仿真节点接入相同话题。这样可以替换地图输入，同时保持局部规划和控制消息接口。 [单机案例](https://github.com/ZJU-FAST-Lab/ego-planner-swarm/blob/23a8d5a191711dd65633df689bd00f55d4dea8f9/Readme.md#L35) [地图入口与规划 launch](https://github.com/ZJU-FAST-Lab/ego-planner-swarm/blob/23a8d5a191711dd65633df689bd00f55d4dea8f9/src/planner/plan_manage/launch/single_run_in_sim.launch.py#L33)
2. `EGOReplanFSM::init` 设置定时器和订阅者，`execFSMCallback` 负责从输入就绪进入规划状态，再由 `callReboundReplan` 请求优化轨迹。 [状态机入口](https://github.com/ZJU-FAST-Lab/ego-planner-swarm/blob/23a8d5a191711dd65633df689bd00f55d4dea8f9/src/planner/plan_manage/src/ego_replan_fsm.cpp#L464) [重规划入口](https://github.com/ZJU-FAST-Lab/ego-planner-swarm/blob/23a8d5a191711dd65633df689bd00f55d4dea8f9/src/planner/plan_manage/src/ego_replan_fsm.cpp#L783)
3. 轨迹服务接收 B 样条控制点后生成可求值的轨迹，定时器再从轨迹提取位置、速度等命令。课程探针读取控制点、命令和里程计三段，对单机闭环的首段数据做时间、有限值和变化量断言。 [轨迹订阅](https://github.com/ZJU-FAST-Lab/ego-planner-swarm/blob/23a8d5a191711dd65633df689bd00f55d4dea8f9/src/planner/plan_manage/src/traj_server.cpp#L27) [轨迹求值](https://github.com/ZJU-FAST-Lab/ego-planner-swarm/blob/23a8d5a191711dd65633df689bd00f55d4dea8f9/src/planner/plan_manage/src/traj_server.cpp#L163) [课程探针](check-topic.py)
