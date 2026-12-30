# W20 P031 Isaac GR00T 复现

按官方 README 的本地 `ReplayPolicy` 调试模式跑通真实 `demo_data/droid_sample`。Ubuntu 22.04、Python 3.12.13、NumPy 2.6.0、Pandas 2.2.3、PyArrow 27.0.0、FFmpeg 8.1.2。FFmpeg 8.1.2 是本机已有的 CPU 解码器。私有源码副本延迟训练模型导入，并用 FFmpeg 向上游数据加载器返回 RGB 帧，保留原服务分支、数据加载、动作分块和上游客户端。服务仅监听独立网络命名空间中的 `127.0.0.1:5555`。 [README 回放说明](https://github.com/NVIDIA/Isaac-GR00T/blob/83485ee431d67abd90f3d7032e917df368bef05f/README.md#L555)

| 阶段 | 结果 | 证据 |
| --- | --- | --- |
| 私有环境与输入 | 15 个官方文件经校验，其中 9 个 LFS 资产与固定提交指针的尺寸和 SHA-256 相符，3 段、844 帧元数据 | [版本](../../../runs/W20/P031/20261230T021546Z-env.yUx3zQ/pip-freeze.txt) [输入摘要](../../../runs/W20/P031/20261230T021548Z-fetch.jEKWse/inputs.sha256) |
| 官方回放模式 | episode 1、2 共 677 帧，双摄像头每个观察形状 `1×2×180×320×3`、15 Hz 输入。6 个 40 帧块与原始动作逐元素相等，包含两次尾段各 37 帧填充。末端、夹爪和关节宽度依次为 9、1、7 | [官方回放实测](../../../runs/W20/P031/20261230T022847Z-official.2p6Sno/metrics.json) [本地服务日志](../../../runs/W20/P031/20261230T022847Z-official.2p6Sno/server.log) |
| 上游测试 | 27 项通过，覆盖时间轴协议、参数兼容和初始动作存储 | [日志](../../../runs/W20/P031/20261230T022803Z-upstream-test.JHhkIs/stdout.log) |
| 课程断言 | episode 0 的 3 个动作块与原数据逐元素一致，错误的单通道图像被服务器拒绝，随后原进度回放可继续 | [课程指标](../../../runs/W20/P031/20261230T022847Z-contract.Af1F3n/metrics.json) [拒绝证据](../../../runs/W20/P031/20261230T022847Z-contract.Af1F3n/server.log) |
| N1.7 零样本推理 | 暂未实跑。官方必须先获得 `nvidia/Cosmos-Reason2-2B` 的授权，本次不带凭据的配置读取实际返回 HTTP 401。GPU 运行环境另需恢复 | [HTTP 结果](../../../runs/W20/P031/20261230T021438Z-offline.jLZqlC/stdout.log) [模型访问页](https://huggingface.co/nvidia/Cosmos-Reason2-2B) |

源码许可证 Apache-2.0。NVIDIA 样例来自官方发布的 DROID 转换目录，转换源数据卡标注 Apache-2.0。Parquet、摄像头文件和任务文本仅在本机复现目录使用，报告只保存输入摘要和形状统计。全模型推理的产物和误差待单独验证。 [样例目录](https://github.com/NVIDIA/Isaac-GR00T/tree/83485ee431d67abd90f3d7032e917df368bef05f/demo_data/droid_sample) [DROID 转换数据卡](https://huggingface.co/datasets/lerobot/droid_1.0.1) [N1.7 官方命令](https://github.com/NVIDIA/Isaac-GR00T/blob/83485ee431d67abd90f3d7032e917df368bef05f/README.md#L358)

```bash
cd /home/ps/ThirdWorks/allWorks
tools/run-check.sh W20 P031 env 180 -- bash "$PWD/projects/W20/P031/env.sh"
tools/run-check.sh W20 P031 fetch 150 -- "$PWD/envs/P031/replay-cpu/bin/python" "$PWD/projects/W20/P031/fetch_assets.py"
tools/run-check.sh W20 P031 official 150 -- bash "$PWD/projects/W20/P031/run.sh"
tools/run-check.sh W20 P031 upstream-test 85 -- bash "$PWD/projects/W20/P031/run.sh" --upstream
tools/run-check.sh W20 P031 contract 120 -- bash "$PWD/projects/W20/P031/run.sh" --contract
```
