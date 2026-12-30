# P075 LiveKit Agents 本地会话复现

沿用上游示例的 AgentSession.run 会话验证方法，将模型适配器接到 P056 本机的 Qwen3.5 0.8B CPU 服务。进程运行在独立网络命名空间，不使用 LiveKit Cloud。 [上游会话示例](https://github.com/livekit/agents/blob/d4f413da12265c0e65b8df4a88284594afc8841f/examples/frontdesk/test_agent.py#L42)

~~~bash
cd /media/ps/lanyuebot/ThirdWorks/allWorks
bash projects/W35/P075/verify.sh
bash projects/W35/P075/verify.sh contract
~~~

两轮文本实际返回 red 和 blue。另一个独立进程复跑得到相同结果。选定上游会话单测 3 项通过。真实房间音频和公网 WebRTC 传输有独立验收路径。 [部署命令](../../../runs/W35/P075/20261230T014529Z-env.cCzIWN/argv.sh)

## 本次验收证据

| 阶段 | 命令 | 输出 | 退出码 |
| --- | --- | --- | --- |
| 环境 | [命令](../../../runs/W35/P075/20261230T014529Z-env.cCzIWN/argv.sh) | [输出](../../../runs/W35/P075/20261230T014529Z-env.cCzIWN/pip-freeze.txt) | [退出码](../../../runs/W35/P075/20261230T014529Z-env.cCzIWN/exit-code.txt) |
| 官方案例 | [命令](../../../runs/W35/P075/20261230T014719Z-official.Gr5KUC/argv.sh) | [输出](../../../runs/W35/P075/20261230T014719Z-official.Gr5KUC/metrics.json) | [退出码](../../../runs/W35/P075/20261230T014719Z-official.Gr5KUC/exit-code.txt) |
| 上游测试 | [命令](../../../runs/W35/P075/20261230T014529Z-upstream-test.JYhJE8/argv.sh) | [输出](../../../runs/W35/P075/20261230T014529Z-upstream-test.JYhJE8/stdout.log) | [退出码](../../../runs/W35/P075/20261230T014529Z-upstream-test.JYhJE8/exit-code.txt) |
| 课程断言 | [命令](../../../runs/W35/P075/20261230T014928Z-contract.txhWXU/argv.sh) | [输出](../../../runs/W35/P075/20261230T014928Z-contract.txhWXU/metrics.json) | [退出码](../../../runs/W35/P075/20261230T014928Z-contract.txhWXU/exit-code.txt) |
