# P098 许可核对

| 范围 | 核对结论 | 原文 |
| --- | --- | --- |
| dm_control 主项目源码 | GitHub 项目标记 Apache-2.0。按 `1.0.54` 对应提交核对许可证和作者声明。 | [LICENSE](https://github.com/google-deepmind/dm_control/blob/45eab8c8187dcc87cb460cceb336c6da6a363226/LICENSE) · [AUTHORS](https://github.com/google-deepmind/dm_control/blob/45eab8c8187dcc87cb460cceb336c6da6a363226/AUTHORS) |
| 官方 cartpole 任务 | 本例从安装好的 SDK 加载随仓库提供的 `cartpole.xml` 与公共模型配置。记录仅归档程序生成的数值轨迹。 | [模型入口](https://github.com/google-deepmind/dm_control/blob/45eab8c8187dcc87cb460cceb336c6da6a363226/dm_control/suite/cartpole.xml) · [任务代码](https://github.com/google-deepmind/dm_control/blob/45eab8c8187dcc87cb460cceb336c6da6a363226/dm_control/suite/cartpole.py) |
| 运行依赖 | `dm_env`、`dm-tree`、`labmaze` 等由公开轮包提供。该案例只读取 cartpole 任务资产，未另行取用 Labmaze 地图、纹理、机器人运行数据或权重。 | [依赖锁](../../labs/P098/requirements.lock) · [Labmaze 项目](https://pypi.org/project/labmaze/) |

若扩展到其他任务或分发模型资产，按所选文件及发行包元数据单独核对许可范围。 [Apache 许可证原文](https://www.apache.org/licenses/LICENSE-2.0)
