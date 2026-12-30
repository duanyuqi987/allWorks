# P098 Cartpole 固定种子回放

从增量工程目录运行。

```bash
bash labs/P098/verify.sh env
bash labs/P098/verify.sh offline
bash labs/P098/verify.sh official
bash labs/P098/verify.sh upstream-test
bash labs/P098/verify.sh contract
```

## 场景与验收语义

L0 教学例用标准库实现线性近似小角度模型，验证 `FIRST`、`MID`、`LAST`、随机重置、奖励和非法动作。真实 L1 用例使用官方 `suite.load("cartpole", "balance", task_kwargs=...)`，时限 `0.20 s`，固定开环动作 $u_k=0.35\sin(0.35k)$。 [L0 代码](../../labs/P098/demo.py) · [L1 代码](../../labs/P098/control_trial.py)

| 对照 | 实验动作 | 预期 |
| --- | --- | --- |
| 同种子回放 | 用种子 42 各自新建两次任务，输入同一动作序列 | 每个步类型、奖励、折扣、观察和 `qpos` 一致 |
| 异种子 | 种子改为 43，动作保持一致 | 初始广义位置有可测差异 |
| 零动作 | 种子保持 42，将动作改为零 | 最终广义位置与开环动作有差异 |
| 负例 | 输入空数组、两个元素、超出上界的值和 NaN | 分别拒绝，物理时间和位置保持在重置时的值 |
| 时间上限 | 推进到 `0.20 s` | `FIRST` 的奖励和折扣为空，`LAST` 折扣 `1.0`，中间奖励在 `[0,1]` |

这里的回放验证从种子和动作复现环境轨迹。通过条件使用逐样本比较，奖励之和同时留作可查的摘要。奖励值来自官方任务。 [原始任务代码](https://github.com/google-deepmind/dm_control/blob/45eab8c8187dcc87cb460cceb336c6da6a363226/dm_control/suite/cartpole.py#L204) · [负例实现](../../labs/P098/test_contract.py)

## 1.0.54 发行环境实测

2026-12-30 14:31:21（UTC+08:00），`dm_control 1.0.54` 与 MuJoCo `4.2.0` 在 CPU 上执行官方 `cartpole/balance`。控制与物理周期均为 `0.01 s`。 [运行命令](../../runs/W49/P098/20261230T063121Z-official.PpF7mb/argv.sh) · [原始指标](../../runs/W49/P098/20261230T063121Z-official.PpF7mb/metrics.json)

| 指标 | 实测 |
| --- | --- |
| 步数与终止 | `20` 步，`0.20 s` 返回 `LAST`，折扣 `1.0` |
| 累计奖励 | `19.7581489300` |
| 同种子 | 逐样本完全一致 |
| 异种子初态 | 广义坐标分量最大差 `0.0518971` |
| 零动作终态 | 广义坐标分量最大差 `0.0275620` |

离线 `3` 项、官方发行包原始测试 `4` 项、真实契约 `2` 项均通过。原始用例包括加载检查和官方 `cartpole/balance` 确定性检查。课程拒绝空数组、形状错误、越界及 NaN，拒绝时物理时钟仍为 `0`。 [四组完整轨迹](../../runs/W49/P098/20261230T063121Z-official.PpF7mb/episode_traces.json) · [上游测试](../../runs/W49/P098/20261230T063121Z-upstream-test.OIergy/stderr.log) · [全阶段退出码](status.md)

## 旧版基线实测

2026-12-30 14:18:54（UTC+08:00）用 `dm_control 1.0.20` 和 MuJoCo `3.1.6` 验证通过，退出码为 `0`。物理与控制周期均为 `0.01 s`，动作规格为 `float64 (1,)`、范围 `[-1,1]`，观察为 `position (3,)` 和 `velocity (2,)`。 [指标](../../runs/W49/P098/20261230T061854Z-runtime-baseline.vW9Lzl/metrics.json) · [退出码](../../runs/W49/P098/20261230T061854Z-runtime-baseline.vW9Lzl/exit-code.txt)

| 指标 | 实测 |
| --- | --- |
| 步数与终止 | `20` 步，在 `0.20 s` 返回 `LAST`，折扣 `1.0` |
| 累计奖励 | `19.7581489300` |
| 同种子 | 逐样本完全一致 |
| 异种子初态 | 广义坐标分量最大差 `0.0518971` |
| 零动作终态 | 广义坐标分量最大差 `0.0275620` |

坐标分量包含小车位移和铰链角度，各自单位为米和弧度。表中的最大差作为复现检查值，具体分量可在轨迹文件查询。 [四组轨迹与动作](../../runs/W49/P098/20261230T061854Z-runtime-baseline.vW9Lzl/episode_traces.json)
