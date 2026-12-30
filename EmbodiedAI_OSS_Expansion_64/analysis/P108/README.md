# P108 Robosuite 操作仿真

W52 · A13。用 Panda 机械臂在 MuJoCo 中运行 `PickPlaceCan`，学习环境注册、复合控制器、动作接口、仿真状态和回放。

稀疏检出固定在 Robosuite 1.5.2 的 `5ce6643f3092639d08f7b0f90ed1c6a84f50552c`，用于源码分析。实际仿真使用已核验来源的 v1.5.0，提交 `1a8701b90c07c6595ace4af9935d7c5ebe1baed3`。上游回放脚本取自固定检出，其 Git blob 与 v1.5.0 同路径一致。

学习顺序建议从 `make → reset → action_spec → step` 看起，再跟踪单个控制周期内的物理步进。课程回放保存首帧状态和动作，验证同条件下的状态序列。六个小动作只覆盖环境接口和物理步进，`task_success=false`。

[验收状态](status.md) · [源码路径](SOURCE_MAP.md) · [运行环境](ENV.md) · [实测](EXPERIMENT.md) · [许可](LICENSE_REVIEW.md) · [复跑命令](../../labs/P108/README.md)
