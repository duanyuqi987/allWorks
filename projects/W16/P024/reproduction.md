# W16 P024 LocoMuJoCo 复现

在 Ubuntu 22.04.5、Python 3.12.13、MuJoCo 4.2.0 和 JAX 0.10.1 的 CPU 环境复现官方 README 的 `UnitreeH1` + `DefaultDatasetConf(["squat"])`。保留 `n_substeps=20`，将窗口回放改成无界面且固定为 1 段 64 帧，通过上游 `ExtendTrajData` 收集姿态。两次独立运行的 `qpos.npy` 字节相同，摘要为 `00329db190a1818b8061691ed248f67b9d2f0fcb06297e3c5bf97a9f10152325`。[官方用例](https://github.com/robfiras/loco-mujoco/blob/663605c5e1ac1a2cf1b6c05e331ac262e41718fb/README.md#L85)

| 对象 | 实际结果 | 证据 |
| --- | --- | --- |
| 私有环境 | 测试依赖与运行依赖解析后 `uv pip check` 通过 | [依赖版本锁定](../../../runs/W16/P024/20261230T020524Z-env.oI6ciS/pip-freeze.txt) |
| 官方 CPU 回放 | 64 帧，控制间隔 0.02 s，`qpos` 26 列，19 个执行器。下蹲参考基座高度 0.699599–1.084450 m，最大单关节峰峰行程 1.725678 rad。轨迹有效 2998 帧，缓存补齐至 100000 行 | [首次取证](../../../runs/W16/P024/20261230T020925Z-official.4GXMaW/metrics.json) [独立重跑](../../../runs/W16/P024/20261230T020933Z-official.aGdC1B/metrics.json) |
| 上游离线测试 | 9 项通过，含工厂错误输入、无窗轨迹回放与参数传递 | [测试输出](../../../runs/W16/P024/20261230T020715Z-upstream-test.zkIRsE/stdout.log) |
| 课程断言 | 2 项通过，检查逐帧一致性和非法数据集合类型。首轮只固定了 JAX 时 CPU 起点变化，补上 NumPy 种子后通过 | [首次断言](../../../runs/W16/P024/20261230T020800Z-contract.BTiFra/stderr.log) [复验](../../../runs/W16/P024/20261230T020942Z-contract.B65oDP/stderr.log) |

H1 网格与 XML 来自上游模型库提交 `1aeea8b21cb160ff9f24d9ee8198661c9591f245`。`squat.npz` 固定在官方数据修订 `75479db3e07a86a4477982ca8a706b8a45828974`，SHA-256 `ebb157048be504f5e90b669c98709db25d50272de69fc203909b7a75e1e95d3d`。官方数据卡标注 CC BY-NC-ND 4.0，本地非商用学习验证使用，原始素材和轨迹均存放在本地证据目录。大型轮包按发行文件摘要校验，Python 源码从上游固定提交复制到私有缓存。[模型仓库](https://github.com/robfiras/loco-mujoco-models) [数据许可](https://huggingface.co/datasets/robfiras/loco-mujoco-datasets) [输入摘要](../../../runs/W16/P024/20261230T014319Z-fetch.im3EHh/inputs.sha256) [轮包摘要](../../../runs/W16/P024/20261230T020300Z-fetch.pdHGQc/wheels.json)

```bash
cd /home/ps/ThirdWorks/allWorks
tools/run-check.sh W16 P024 fetch 480 -- bash "$PWD/projects/W16/P024/fetch-assets.sh"
tools/run-check.sh W16 P024 fetch 480 -- /usr/bin/python3 "$PWD/projects/W16/P024/fetch_wheels.py"
tools/run-check.sh W16 P024 env 480 -- bash "$PWD/projects/W16/P024/env.sh"
tools/run-check.sh W16 P024 official 180 -- bash "$PWD/projects/W16/P024/run.sh"
tools/run-check.sh W16 P024 upstream-test 180 -- bash "$PWD/projects/W16/P024/run.sh" --upstream
tools/run-check.sh W16 P024 contract 180 -- bash "$PWD/projects/W16/P024/run.sh" --contract
```
