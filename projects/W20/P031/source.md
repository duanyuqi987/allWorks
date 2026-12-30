# W20 P031 Isaac GR00T 源码分析

固定提交 `83485ee431d67abd90f3d7032e917df368bef05f`。本地复现 README 的 `ReplayPolicy`。同一个服务入口也支持 GR00T 模型推理，带检查点运行时需要获准访问 `nvidia/Cosmos-Reason2-2B`。 [上游 README](https://github.com/NVIDIA/Isaac-GR00T/blob/83485ee431d67abd90f3d7032e917df368bef05f/README.md#L555)

| 源码位置 | 实际输入输出 |
| --- | --- |
| `gr00t/eval/run_gr00t_server.py:91` | 上游服务用 `model_path` 选择 `Gr00tPolicy`，或根据样例路径建立 `ReplayPolicy` 并启动 `PolicyServer`。回放要求正整数 `execution_horizon`；本次只绑定隔离回环。 [服务入口](https://github.com/NVIDIA/Isaac-GR00T/blob/83485ee431d67abd90f3d7032e917df368bef05f/gr00t/eval/run_gr00t_server.py#L91) |
| `gr00t/data/dataset/lerobot_episode_loader.py:347,401` | 从官方 Parquet 读取向量和任务索引，按 `modality.json` 切分末端、夹爪、关节，按配置与原视频键做名称对齐并获取选定摄像头帧。平台适配仅替换 RGB 帧解码边界。 [Parquet 加载](https://github.com/NVIDIA/Isaac-GR00T/blob/83485ee431d67abd90f3d7032e917df368bef05f/gr00t/data/dataset/lerobot_episode_loader.py#L347) |
| `gr00t/policy/replay_policy.py:126,308,376` | 严格检查 RGB 尺寸、数据类型、批次和时间轴；从已载入的任务动作截取 40 帧并复制最后一帧补齐。每次回放游标前进 8 帧，`reset` 可切换 episode。 [动作回放](https://github.com/NVIDIA/Isaac-GR00T/blob/83485ee431d67abd90f3d7032e917df368bef05f/gr00t/policy/replay_policy.py#L308) |
| `gr00t/policy/gr00t_policy.py:70,381` | 模型路径解析模态、构造模型输入，执行模型前向并反变换动作。模型分支仍待获权测试。本次由上游 `PolicyClient` 经本机 ZMQ 请求、批量观察验证与录制动作回放。 [模型动作入口](https://github.com/NVIDIA/Isaac-GR00T/blob/83485ee431d67abd90f3d7032e917df368bef05f/gr00t/policy/gr00t_policy.py#L381) |
