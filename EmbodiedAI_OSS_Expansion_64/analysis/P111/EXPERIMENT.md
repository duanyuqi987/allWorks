# P111 FetchReach-v4 CPU 实验

原版仿真环境的零动作对照完成 50 步并触发时间上限，末端到目标的距离为 0.15359 m。课程控制选择沿目标误差方向移动，终点距离为 0.00052345 m，成功标志为真。同种子重复指标相等，另外验证了不同种子的初始目标差异。两组的仿真提前结束标志均为假。 [零动作数据](../../runs/W52/P111/20261230T070352Z-official.mXPlhv/metrics.json) · [目标控制数据](../../runs/W52/P111/20261230T070352Z-contract.3IuUSX/metrics.json)

固定源码下选择的八项键名、MuJoCo 标量关节及 mocap 约束上游断言通过，另外 12 项未在本次筛选范围。首次 pytest 默认导入了缺失模型资产的稀疏工作树。使用 `--import-mode=importlib` 后读取发布 wheel 中的原版模型资产。 [筛选测试结果](../../runs/W52/P111/20261230T070620Z-upstream-test.y0IKiM/stdout.log)

~~~bash
cd EmbodiedAI_OSS_Expansion_64
bash scripts/run-check.sh P111 contract 100 -- bash -c '
  py="$EW_BASE_ROOT/envs/P018/c2ff1f113b711af15cf85e6fcec1de00c304a6e4/bin/python"
  export PYTHONPATH="$EW_ROOT/envs/P111/pypi-overlay"
  "$py" "$EW_LAB/reach-case.py" --active
'
~~~
