# P114 Pinocchio 机械臂动力学实测

原版 `overview-simple.py` 完成六关节机械臂的 RNEA。官方 RNEA 和 ABA 绑定测试共 8 项通过。 [原版示例](../../runs/W54/P114/20261230T070857Z-official.143Y6y/stdout.log) · [上游测试](../../runs/W54/P114/20261230T071050Z-upstream-test.qIUZI0/stdout.log)

课程生成 16 组可重复输入，按 RNEA 得到力矩再由 ABA 反算加速度，最大绝对残差为 `4.885e-15`。CRBA 的最小质量矩阵特征值为 0.34174，采样中质量矩阵均为正定。SE(3) 上的指数与对数对照单独通过。 [动力学指标](../../runs/W54/P114/20261230T071150Z-contract.zGavsF/metrics.json) · [SE(3) 检查](../../runs/W54/P114/20261230T071150Z-offline.479anU/stdout.log)

~~~bash
cd EmbodiedAI_OSS_Expansion_64
bash scripts/run-check.sh P114 contract 90 -- bash -c '
  "$EW_ROOT/envs/P114/venv/bin/python" "$EW_LAB/dynamics-contract.py"
'
~~~
