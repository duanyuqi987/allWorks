# P096 许可核对

| 范围 | 核对结论 | 原文 |
| --- | --- | --- |
| MuJoCo 主项目源码 | GitHub 项目标记 Apache-2.0，按发行提交核对根目录文本。 | [发行源码 LICENSE](https://github.com/google-deepmind/mujoco/blob/de0e1b204e988a2a014e24dcf17883f272fc119c/LICENSE) |
| 发布的 Python 组件 | 同版的 `mujoco`、`mujoco-core`、`mujoco-studio` 和 WASM 组件按各自公开发行包获取。依赖目录与日志留在本机项目环境与运行目录。 | [PyPI 发行文件](https://pypi.org/project/mujoco/4.2.0/#files) · [环境锁](../../labs/P096/requirements.lock) |
| 教学模型 | 自建球和摆杆使用基本几何体、明示质量与惯量。没有独立下载真机网格、数据集、权重或固件。 | [实验模型目录](../../labs/P096/models) |

后续若分发非本例资产，须根据其具体来源及包内声明核对授权。项目根目录的源码许可证是本课程阅读入口。 [Apache 许可证原文](https://www.apache.org/licenses/LICENSE-2.0)
