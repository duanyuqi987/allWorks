# P019 MuJoCo Menagerie 源码学习记录

提交 0b8773ab17a2472e819ac366cd9f73d4df352435。选用 Unitree G1 的官方模型目录，该目录 BSD-3-Clause，仓库其余通用代码按顶层 Apache-2.0。[G1 许可](https://github.com/google-deepmind/mujoco_menagerie/blob/0b8773ab17a2472e819ac366cd9f73d4df352435/unitree_g1/LICENSE)

1. scene.xml 包含 g1.xml 并定义平面与视觉设置。G1 的 compiler 规定角度使用弧度，网格从 assets 解析；场景加载由 MuJoCo 负责解析 include、网格和动力学树。[场景](https://github.com/google-deepmind/mujoco_menagerie/blob/0b8773ab17a2472e819ac366cd9f73d4df352435/unitree_g1/scene.xml#L1) · [G1 配置](https://github.com/google-deepmind/mujoco_menagerie/blob/0b8773ab17a2472e819ac366cd9f73d4df352435/unitree_g1/g1.xml#L1)
2. g1.xml 的 actuator 列表给出 29 个可控自由度。浮动基座用一个自由关节表达，基座位置和四元数使 qpos 维度比速度维度多 1。stand 提供起始姿态和配套控制目标，可用 mj_resetDataKeyframe 一次恢复到 data。[执行器](https://github.com/google-deepmind/mujoco_menagerie/blob/0b8773ab17a2472e819ac366cd9f73d4df352435/unitree_g1/g1.xml#L296) · [初始帧](https://github.com/google-deepmind/mujoco_menagerie/blob/0b8773ab17a2472e819ac366cd9f73d4df352435/unitree_g1/g1.xml#L340)
3. 上游测试覆盖资源闭包的 include、编译目录、缺失引用、资源冲突，以及从隔离的资产字典编译模型；课程额外检查 G1 真实场景步进、关节和控制维度及缺网格错误。[上游闭包测试](https://github.com/google-deepmind/mujoco_menagerie/blob/0b8773ab17a2472e819ac366cd9f73d4df352435/python/tests/test_closure.py#L33)

短程步进验证的是场景编译和有限动力学状态。长程平衡、行走控制及实体机器人状态仍需独立验收。
