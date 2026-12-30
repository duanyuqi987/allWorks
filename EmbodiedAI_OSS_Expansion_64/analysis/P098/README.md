# P098 dm_control 控制任务层

W49 对应原始记录 A03。`dm_control` 将 MuJoCo 动力学封装成任务环境，组织模型加载、随机重置、动作规格、观察、奖励与终止。P096 负责物理引擎，本项目负责训练或控制程序直接消费的任务接口。`suite` 是课程的最短入口，`composer` 和 `mjcf` 用于组合更复杂的任务与模型。 [项目索引](../../inventory/project_index.csv) · [上游仓库及教程](https://github.com/google-deepmind/dm_control)

实验使用官方 `cartpole/balance`，读取一维动作和结构化观察。固定动作序列用于核验同种子轨迹，异种子和零动作作为对照。无效形状、越界和非有限动作由实验的接口检查拒绝，并断言拒绝时仿真时钟与广义位置未变化。 [源码地图](SOURCE_MAP.md) · [环境](ENV.md) · [实测与复跑](EXPERIMENT.md) · [许可](LICENSE_REVIEW.md)
