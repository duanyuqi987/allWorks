# P097 官方摆杆基准与后端对照

用上游 `testspeed.py` 在 CPU 完成两个世界各 16 步的官方 `pendula.xml` 基准，两世界均收敛。原版数学测试 29 项通过。 [基准结果](../../runs/W49/P097/20261230T065741Z-official.anSVxs/stdout.log) · [上游测试](../../runs/W49/P097/20261230T065646Z-upstream-test.FhqbWj/stdout.log)

课程契约使用同一官方模型，在 MuJoCo 原生 CPU、Warp CPU 和 Warp CUDA 各运行 16 步。两个 Warp 世界的批内位置差均为 0。相对原生 MuJoCo，Warp CPU 和 GPU 最大 `qpos` 差分别为 `3.1212e-7` 和 `3.1165e-7`。 [指标](../../runs/W49/P097/20261230T070036Z-contract.yWqDkr/metrics.json)

~~~bash
cd EmbodiedAI_OSS_Expansion_64
bash scripts/run-check.sh P097 official 550 -- bash -c '
  export PYTHONPATH="$EW_REPO" WARP_CACHE_PATH="$EW_ROOT/cache/P097/warp"
  py="$EW_BASE_ROOT/envs/P018/c2ff1f113b711af15cf85e6fcec1de00c304a6e4/bin/python"
  "$py" "$EW_REPO/mujoco_warp/testspeed.py" "$EW_REPO/mujoco_warp/test_data/pendula.xml" \
    --device cpu --nworld 2 --nstep 16 --format json
'
~~~
