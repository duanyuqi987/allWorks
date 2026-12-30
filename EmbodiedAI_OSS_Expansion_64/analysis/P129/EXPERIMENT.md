# P129 SpotMini Mini 站姿仿真

原版 Spot 类和站姿推进 100 步，虚拟时长 0.2 秒。12 路电机状态全部有限，末态机身高度约 0.16739 m，台面有 4 个接触。独立运行验证相同初值的机身高度和接触数量。离线测试检查五个角度边界。 [原版站姿](../../runs/W58/P129/20261230T072833Z-official.XvWOrn/metrics.json) · [重复检查](../../runs/W58/P129/20261230T073003Z-contract.V6elJu/metrics.json)

固定项目的测试入口主要用于驱动板和串口程序。当前 CPU 站姿案例没有独立上游仿真套件，负方向和跨周期测试由课程脚本记录。 [离线角度检查](../../runs/W58/P129/20261230T073048Z-offline.7l606B/stdout.log)

~~~bash
cd EmbodiedAI_OSS_Expansion_64
bash scripts/run-check.sh P129 contract 100 -- bash -c '
  PYTHONPATH="$EW_REPO" "$EW_ROOT/envs/P105/venv/bin/python" "$EW_LAB/stand-case.py" --repeat
'
~~~
