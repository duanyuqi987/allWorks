# P017 Isaac Lab 环境与 CUDA Cartpole 复现

本轮固定上游发行版 `v2.3.1`（`5c2ec81cb17532d32f7922dd7fcaae40d123b71a`），使用已安装的 Isaac Sim `4.5.0.0` 和 PhysX GPU 动力学。原默认分支快照 `9ac1da9d12192428ccf6f27a22f057e5aa812655` 的 Isaac Sim 6.3 和 Newton 验收待部署。 [发行版源码锁](checkout.json) · [默认分支源码锁](checkout-initial.json) · [源码导读](source.md)

## 环境

| 项目 | 实跑版本与配置 |
| --- | --- |
| 工作站 | Ubuntu 22.04.5，活动内核 `6.8.0-163-generic`，NVIDIA 驱动 `595.112.13` |
| GPU | RTX 5080，CUDA 架构 `sm_120`，16,303 MiB，运行时仅枚举一个 Vulkan GPU |
| 现有环境 | `/home/ps/anaconda3/envs/isaaclab/bin/python`（CPython 3.10.20），PyTorch `2.12.0+cu130`，CUDA 13.0，Warp 1.14.0 |
| 项目内增量包 | `flatdict==4.0.1`、`gymnasium==1.2.0`、`rsl-rl-lib==3.0.1`、上游原始测试使用的 pytest 8.4.2 |
| 项目隔离 | Kit 应用配置、副本缓存、Python 增量依赖及本地 USD 均在 `envs/P017/isaacsim45`，检查点、回放和日志在 `runs/W14/P017` |

`prepare` 需要已授权安装的 Isaac Sim 4.5 和兼容的 NVIDIA 驱动。它优先复用项目内已有的官方扩展缓存，新建时从 `$HOME/.local/share/ov/data/exts/v2` 复制，也可以设定 `P017_ISAACSIM_EXTENSIONS`。可用 `P017_ISAACSIM_PYTHON` 和 `P017_VULKAN_ICD` 覆盖解释器及进程级 NVIDIA ICD 路径。三个 USD 从 NVIDIA 官方 4.5 资产根镜像，校验主模型、相对网格引用和地面模型。 [训练依赖锁](isaacsim45-requirements.lock) · [测试依赖锁](isaacsim45-tests.lock) · [USD 哈希](cartpole-assets.sha256)

## 执行

在 `allWorks` 根目录运行。已有缓存的工作站可用 `P017_INSTALL_OFFLINE=1 bash projects/W14/P017/verify.sh prepare` 验证本地准备阶段。

```bash
bash projects/W14/P017/verify.sh prepare
bash projects/W14/P017/verify.sh env
official=$(bash projects/W14/P017/verify.sh official) || exit
printf '%s\n' "$official"
run=${official#run=}
run=${run% exit=0}
bash projects/W14/P017/verify.sh contract "${run##*/}"
bash projects/W14/P017/verify.sh upstream-test
```

`official` 执行上游原版 RSL-RL 训练脚本，任务为 `Isaac-Cartpole-v0`，参数为两环境、`cuda:0`、种子 42、无头、一轮训练。回放以本轮自产的检查点和原任务配置为输入，项目脚本把回合上限缩到 0.10 秒，使短回放覆盖重置。它校验检查点 SHA-256 和 PhysX 的 GPU 动力学状态，两次分别启动独立的 Kit 进程并逐步对照。

## 最新验证结果

| 阶段 | 结果 | 原始证据 |
| --- | --- | --- |
| 本地准备与环境 | 退出 0。锁定的 Python 包就位，三个 USD 哈希匹配，PyTorch CUDA 实际运算结果为 140。 | [准备日志](../../../runs/W14/P017/20261230T065840Z-build.LPypb5/stdout.log) · [CUDA 与资产检查](../../../runs/W14/P017/20261230T065841Z-env.H0nQBn/stdout.log) |
| 官方训练 | 退出 0。两环境合计 32 步，完成一轮 PPO。价值函数损失 0.0112，代理损失 −0.0388，熵 1.4324，检查点 45,575 字节。 | [训练日志](../../../runs/W14/P017/20261230T065842Z-official.Vbdryc/stdout.log) · [指标与检查点哈希](../../../runs/W14/P017/20261230T065842Z-official.Vbdryc/metrics.json) |
| 两次独立回放 | 退出 0。每次两环境各 20 步、6 次重置，奖励和 0.5653359591960907。观察、动作、奖励、关节位置、完成标志的逐步最大绝对差均为 0。 | [回放指标](../../../runs/W14/P017/20261230T065848Z-contract.SuohpC/metrics.json) · [第一轮轨迹](../../../runs/W14/P017/20261230T065848Z-contract.SuohpC/first.json) · [第二轮轨迹](../../../runs/W14/P017/20261230T065848Z-contract.SuohpC/second.json) |
| 上游原始测试 | 退出 0。启用发行版的 pytest 配置，6 个原始仿真上下文测试通过。 | [pytest 日志](../../../runs/W14/P017/20261230T065900Z-upstream-test.6DE8vu/stdout.log) · [JUnit](../../../runs/W14/P017/20261230T065900Z-upstream-test.6DE8vu/junit.xml) |

一轮短训练检验 GPU 仿真、并行采样、PPO 更新、检查点写入和短回放；课程说明里的 G1 三种子速度跟踪及摩擦、质量、延迟对照另需对应场景和评估。当前版本的测试记录包含 PyTorch TorchScript 弃用提示、Isaac Sim 4.5 的接口兼容提示和 RSL-RL 观测组回退提示。 [阶段状态](status.md)
