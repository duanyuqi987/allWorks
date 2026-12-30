# P133 环境

Ubuntu 22.04.5 上的系统 Python 3.10.12 运行 Humble 和虚拟温度节点，Python 3.12.13 用于 ROSA 代理。运行在仅有回环接口的网络和 PID 命名空间，DDS 使用独立 tmpfs 共享内存和域 73。 [ROS 温度采样](../../runs/W61/P133/20261230T072908Z-env.XkiGIM/ros-sample.yaml) [隔离记录](../../runs/W61/P133/20261230T072908Z-env.XkiGIM/isolation.txt)

Python 工具环境采用上游版本范围内的 LangChain 0.3.x 和 PyYAML 6.0.1，已校验的相同 wheel 从相邻项目缓存读取。初次解析发现 LangChain Core 0.3.52 要求 `packaging<25`，并且 LangChain OpenAI 0.3.14 要求 Core 至少为 0.3.53。课程选择 Core 0.3.53 和 packaging 24.2 放入私有前缀。 [依赖声明](https://github.com/nasa-jpl/rosa/blob/ec777da5905aa1d6f78dda92cdc0b8172a328445/pyproject.toml#L25-L39) [首次冲突](../../runs/W61/P133/20261230T072805Z-build.Tm7Qdf/stdout.log) [第二次冲突](../../runs/W61/P133/20261230T073007Z-build.1ZgJsL/stdout.log)

演示的本地脚本模型用于验证工具调用与响应闭环。上游示例的外部 OpenAI 或 Anthropic 服务需要独立授权和配置，Ollama 示例需要本地模型端点。 [上游模型入口](https://github.com/nasa-jpl/rosa/blob/ec777da5905aa1d6f78dda92cdc0b8172a328445/src/turtle_agent/scripts/llm.py#L23-L68)

最终离线安装 62 个锁定 wheel，其中 35 个复用本工作区已核验的发行包，下载 27 个。纯 Python 前缀的 `pip check` 通过。初次依赖检查连同 Humble 的 Python 3.10 包元数据一起枚举，产生工作环境范围以外的缺包诊断。按各解释器实际包路径分别验证后，ROSA 前缀依赖闭合，系统 Humble CLI 实读通过。 [运行锁](../../envs/P133/runtime.lock.json) [复用文件](../../envs/P133/reused-wheels.json) [摘要锁](../../labs/P133/wheels.lock) [隔离前缀检查](../../runs/W61/P133/20261230T073407Z-env.gzEn22/stdout.log)
