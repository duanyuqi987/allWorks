# P131 PPO 学习循环实测

- 官方 `TestLearnLoop` 五项通过，覆盖 CPU actor 更新、迭代计数和回调。 [原版运行](../../runs/W60/P131/20261230T064422Z-official.mRkriH/stdout.log)
- 全套上游测试 297 项通过，12 项按上游配置跳过。没有测试失败。 [完整测试](../../runs/W60/P131/20261230T065027Z-upstream-test.2uhL53/stdout.log)
- RolloutStorage 单独运行 42 项通过。课程契约每个环境采 8 步，在 4 个向量环境完成两次 PPO 更新。1,480 个策略参数的变化 L2 为 0.548350，同种子重跑参数最大差为 0。输出动作形状为 `4×4`。 [存储测试](../../runs/W60/P131/20261230T065027Z-offline.gacUIV/stdout.log) · [课程指标](../../runs/W60/P131/20261230T065027Z-contract.H5O5Ji/metrics.json)

~~~bash
for phase in env official offline upstream-test contract; do
    bash EmbodiedAI_OSS_Expansion_64/labs/P131/verify.sh "$phase" || break
done
~~~

上游夹具提供合成观测和奖励。这个用例验证训练代码、ONNX 导出和种子复跑，机器人任务性能需连接真实的仿真环境另行测量。
