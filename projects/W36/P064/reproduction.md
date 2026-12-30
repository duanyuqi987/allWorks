# W36 P064 Reachy Mini Conversation App 复现

Ubuntu 22.04.5，Python 3.12.13，官方 `uv.lock` 对应 Reachy Mini SDK 1.12.0 及对话应用 1.3.1。MuJoCo 3.3.0 按 SDK 声明安装。实际运行 `reachy-mini-daemon --sim --headless --no-media`，对话应用使用官方 `--ui --no-camera` 以及覆盖到本地地址的 WebSocket 配置。运行时保留真实 SDK、MuJoCo、UI 与协议处理。测试端在同一隔离回环反馈空响应，语音模型、麦克风和实际机器人未启用。 [上游本地模式](https://github.com/pollen-robotics/reachy_mini_conversation_app/blob/2679150eefca398121e6d8685977dd139aee73b0/README.md#L140)

| 阶段 | 结果 | 证据 |
| --- | --- | --- |
| 环境部署 | `uv 0.13.4` 冻结安装。系统已有 GI 1.72 运行库，缺的 GI 开发头从 Ubuntu 同版本包按发行摘要解到私有缓存，`pygobject 3.46.0` 编译和 SDK 导入通过 | [环境](../../../runs/W36/P064/20261230T023425Z-env.7VpzQx/pip-freeze.txt) [开发包摘要](../../../runs/W36/P064/20261230T023425Z-env.7VpzQx/gi-headers.sha256) |
| 官方本地模式 | 上游 daemon `simulation_enabled=true`，返回 7 个有限的头关节状态。官方设置页 HTTP 200，5691 字节，RPC 会话显示 `connected`。收到 `session.update`、`conversation.item.create` 和 `response.create` | [实测指标](../../../runs/W36/P064/20261230T023711Z-official.1mCWzl/metrics.json) [MuJoCo 日志](../../../runs/W36/P064/20261230T023711Z-official.1mCWzl/daemon.log) |
| 上游完整测试 | 862 项通过，无失败或跳过，17.67 s | [最终上游测试](../../../runs/W36/P064/20261230T023903Z-upstream-test.9WMajd/stdout.log) |
| 课程断言 | 空文本 `conversation.say` 返回 JSON-RPC `-32602`，随后本地会话继续正常提供 `conversation.status` | [课程指标](../../../runs/W36/P064/20261230T023711Z-contract.9MNOEO/metrics.json) |

完整测试首轮记录 855 项通过、7 项失败。失败集中于宿主代理被本地测试继承、15 个官方 SVG 的 LFS 正文尚未取得、轮包检查进程找不到 `uv`。测试器仅在运行命名空间清除代理，从固定提交点获取并校验 SVG 原件，用私有 `uv` 编译 wheel。上游目录保持原状，测试时复用其 Git 索引校验未修改的路径命名。源码根许可 Apache-2.0。 [首次测试](../../../runs/W36/P064/20261230T023502Z-upstream-test.A9jtXP/stdout.log) [SVG 摘要](../../../runs/W36/P064/20261230T023711Z-fetch.qMYgSV/avatars.sha256) [许可证](https://github.com/pollen-robotics/reachy_mini_conversation_app/blob/2679150eefca398121e6d8685977dd139aee73b0/LICENSE)

```bash
cd /home/ps/ThirdWorks/allWorks
tools/run-check.sh W36 P064 env 190 -- bash "$PWD/projects/W36/P064/env.sh"
tools/run-check.sh W36 P064 fetch 100 -- "$PWD/envs/P064/2679150eefca398121e6d8685977dd139aee73b0/bin/python" "$PWD/projects/W36/P064/fetch_avatars.py"
tools/run-check.sh W36 P064 official 75 -- bash "$PWD/projects/W36/P064/run.sh"
tools/run-check.sh W36 P064 upstream-test 130 -- bash "$PWD/projects/W36/P064/run.sh" --upstream
tools/run-check.sh W36 P064 contract 75 -- bash "$PWD/projects/W36/P064/run.sh" --contract
```
