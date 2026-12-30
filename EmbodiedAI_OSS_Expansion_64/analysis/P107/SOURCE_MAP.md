# P107 ManiSkill 源码导读

固定 Git 提交 `62ff3a5896b4d5b4cf0ac4c8d79afe600c9404a3`。按 Git 对象核对并导出 376 个 Python 源码、文本配置、文档及测试文件，独立运行副本从该源码导入 `mani_skill`。发布 wheel 提供素材，核对到固定 Git 树的原始字节。 [上游索引](SOURCE_INDEX.md) · [源码清单](../../runs/W51/P107/20261230T072241Z-build.rHyisM/source-blobs.json) · [素材清单](../../runs/W51/P107/20261230T072301Z-build.ere9l3/assets-bounds.json)

| 入口 | 读取重点 |
| --- | --- |
| `demo_random_action.main` | 创建 Gymnasium 环境、设置种子、从动作空间采样并推进到结束信号。 [demo_random_action.py](https://github.com/mani-skill/ManiSkill/blob/62ff3a5896b4d5b4cf0ac4c8d79afe600c9404a3/mani_skill/examples/demo_random_action.py) |
| `PickCubeEnv` | 注册 50 步上限，加载 Panda、桌面、盒和目标，定义课题随机化、奖励与成功谓词。 [pick_cube.py](https://github.com/mani-skill/ManiSkill/blob/62ff3a5896b4d5b4cf0ac4c8d79afe600c9404a3/mani_skill/envs/tasks/tabletop/pick_cube.py) |
| `BaseEnv.reset`、`step`、`get_state`、`set_state` | 重建或重置、应用控制、推进 PhysX、读取终止信号，并在同一拓扑恢复刚体与关节状态。 [sapien_env.py](https://github.com/mani-skill/ManiSkill/blob/62ff3a5896b4d5b4cf0ac4c8d79afe600c9404a3/mani_skill/envs/sapien_env.py) |
| `Panda`、`Camera.get_obs` | Panda 默认装入发布包中的 `panda_v2.urdf`，相机提供 RGB、深度和标定参数。 [panda.py](https://github.com/mani-skill/ManiSkill/blob/62ff3a5896b4d5b4cf0ac4c8d79afe600c9404a3/mani_skill/agents/robots/panda/panda.py) · [camera.py](https://github.com/mani-skill/ManiSkill/blob/62ff3a5896b4d5b4cf0ac4c8d79afe600c9404a3/mani_skill/sensors/camera.py) |
| `solve` | 官方 Panda 规划解使用 MPLib 生成到达、抓取和放置动作，在原任务环境执行。 [pick_cube.py](https://github.com/mani-skill/ManiSkill/blob/62ff3a5896b4d5b4cf0ac4c8d79afe600c9404a3/mani_skill/examples/motionplanning/panda/solutions/pick_cube.py) |

本课的测量入口用同一任务执行少量确定种子的步进，并用原生快照验证回放前提。 [课程断言](../../labs/P107/check-pick-cube.py) · [原版测试调度](../../labs/P107/run-upstream.py)
