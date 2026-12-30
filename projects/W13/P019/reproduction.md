# P019 官方案例复现

官方 G1 场景双跑，29 轴、35 个网格，100 步推进 0.2 秒；上游 12 项和课程 2 项通过。

使用 MuJoCo 3.4.0 从官方 Menagerie 提交加载 unitree_g1/scene.xml，并从站立关键帧以 2 ms 步长在 CPU 上执行 100 步。
两次观测相同，30 个关节含浮动基座，qpos 36、qvel 35、执行器 29、网格数 35。上游测试验证归档与资源闭包。课程断言有限状态和缺网格错误。未启动图形窗口或实体机器人。

~~~bash
cd /media/ps/lanyuebot/ThirdWorks/allWorks
bash projects/W13/P019/verify.sh
~~~

[环境清单](../../../runs/W13/P019/20261229T095915Z-env.ixuKn7/pip-freeze.txt) · [正式运行日志](../../../runs/W13/P019/20261229T100142Z-official.JPrG4b/stdout.log) · [输入摘要](../../../runs/W13/P019/20261229T100142Z-official.JPrG4b/inputs.sha256) · [课程测试](../../../runs/W13/P019/20261229T100152Z-contract.HSqmXS/stderr.log) · [上游测试](../../../runs/W13/P019/20261229T100143Z-upstream-test.BqAkOJ/stdout.log) · [场景加载入口](https://github.com/google-deepmind/mujoco_menagerie/blob/0b8773ab17a2472e819ac366cd9f73d4df352435/README.md#usage) · [仿真指标](../../../runs/W13/P019/20261229T100142Z-official.JPrG4b/metrics.json)
