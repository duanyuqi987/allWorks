# W19 P029 HOVER 复现

Ubuntu 22.04、Python 3.10.12、PyTorch 2.3.1+cpu、MuJoCo 3.1.6，运行上游 H1 PD 示例 `mujoco_viewer_player.py`。上游配置默认引用未随提交发布的参考轨迹，原样入口报 `FileNotFoundError`。验证器将该引用指向本地产生的 100 帧静止测试数据，使用上游 H1 场景、关节指令、PD 公式及物理循环。该结果覆盖软件示例。教师和学生权重的动作跟踪仍待实跑。[原版错误日志](../../../runs/W19/P029/20261230T022814Z-official.XhhzWI/stderr.log)

| 阶段 | 结果 | 证据 |
| --- | --- | --- |
| 环境 | 私有 Python 可用。PHC 固定到上游 submodule 版本并应用 HOVER 自带 Torch 工具补丁。单独缓存 SMPLSim，只延迟训练环境的导入，骨架计算仍用该提交原实现 | [环境与依赖](../../../runs/W19/P029/20261230T022810Z-env.h0fyT9/pip-freeze.txt) [外部提交与补丁摘要](../../../runs/W19/P029/20261230T022715Z-fetch.oDWrtT/vendor-patch.sha256) |
| 官方 PD 示例 | 20 控制周期、80 物理步、仿真 0.4 s，19 执行器，基座高度 0.66397–1.02335 m，最大绝对控制量 158.0 Nm，终止标志 0 次 | [日志](../../../runs/W19/P029/20261230T022820Z-official.vafZq7/stdout.log) [实测指标](../../../runs/W19/P029/20261230T022820Z-official.vafZq7/metrics.json) |
| 上游测试 | 19 项通过，含关节/刚体索引、接触和仿真物理推进 | [上游单元测试](../../../runs/W19/P029/20261230T022827Z-upstream-test.cLcfV1/stderr.log) |
| 课程断言 | 2 项通过，覆盖正确 19 通道时推进 4 个子步和错误 18 通道拒绝 | [断言日志](../../../runs/W19/P029/20261230T022834Z-contract.45Qv3U/stderr.log) |

上游仓库许可证为 Apache-2.0。H1 `scene.xml` SHA-256 `7d8b24f1148af2f3c5cf32975dbd84d6ca3b726f2d308047f8c4e67ed3e6689d`，`mujoco/models/h1.xml` SHA-256 `c54988ab8d0202cc32d5e9c589d8c440509beb8ef5c9b004995918aee2c37c9d`。静止夹具 SHA-256 `9e264d02f8b011f013546eaa4745fd4ba3fde91855a148d7332af10c37af309b`，由 `replay.py` 现场生成并本地保存。降低的基座高度记录了短时位置指令的实际响应，不能用于判断长时平衡或训练效果。[项目许可证](https://github.com/NVlabs/HOVER/blob/8088f6cfb42a8f307dc614735197796a86ce8490/LICENCE)

```bash
cd /home/ps/ThirdWorks/allWorks
tools/run-check.sh W19 P029 fetch 240 -- bash "$PWD/projects/W19/P029/fetch-deps.sh"
tools/run-check.sh W19 P029 env 160 -- bash "$PWD/projects/W19/P029/env.sh"
tools/run-check.sh W19 P029 official 75 -- bash "$PWD/projects/W19/P029/run.sh"
tools/run-check.sh W19 P029 upstream-test 110 -- bash "$PWD/projects/W19/P029/run.sh" --upstream
tools/run-check.sh W19 P029 contract 75 -- bash "$PWD/projects/W19/P029/run.sh" --contract
```
