# P100 Newton CPU 实验

原版 `basic_pendulum` 在 CPU 无头完成默认 100 帧，末状态通过上游的位置和速度检查。初试将帧数减为 32，未满足原版末状态检测。 [默认帧数运行](../../runs/W50/P100/20261230T070804Z-official.SSbeH6/exit-code.txt)

上游 CPU 刚体受力测试通过 114 项和 224 个子测试，101 项按设备筛选排除。独立重复两次上游双摆，逐步轨迹最大差为 0，两刚体中的最大末端位移为 4.3437 m，末帧最低质心为 2.0218 m。初版记录直接保留 Warp 的 NumPy 视图，两份状态在后台被复用。复制每帧后重新核对真实轨迹。 [课程指标](../../runs/W50/P100/20261230T071510Z-contract.Tjr9Eb/metrics.json)

~~~bash
cd EmbodiedAI_OSS_Expansion_64
bash scripts/run-check.sh P100 official 400 -- bash -c '
  export PYTHONPATH="$EW_REPO" WARP_CACHE_PATH="$EW_ROOT/cache/P100/warp"
  py="$EW_BASE_ROOT/envs/P018/c2ff1f113b711af15cf85e6fcec1de00c304a6e4/bin/python"
  "$py" -m newton.examples basic_pendulum --device cpu --viewer null --num-frames 100 --test
'
~~~
