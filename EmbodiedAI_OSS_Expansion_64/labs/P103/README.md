# P103 复跑入口

先用标准库执行离线断言和合成输入示例。L1 在只读本地镜像中的 Gazebo Harmonic 和 Humble 下运行，要求 `requirements.lock` 中的镜像摘要可用。

```bash
cd /media/ps/lanyuebot/ThirdWorks/allWorks/EmbodiedAI_OSS_Expansion_64
bash scripts/run-check.sh P103 offline 25 -- /usr/bin/python3 -m unittest discover -v
bash scripts/run-check.sh P103 offline 25 -- /usr/bin/python3 demo.py
bash scripts/run-check.sh P103 env 30 -- bash setup.sh env
bash scripts/run-check.sh P103 official 40 -- bash setup.sh official
bash scripts/run-check.sh P103 upstream-test 180 -- bash setup.sh upstream-test
bash scripts/run-check.sh P103 contract 55 -- bash setup.sh bridge
```

上游测试读取 `cache/P103/source-1f03fd8b5c61b68361dd5a8ea42532873eae810a/test` 中的测试、夹具和配置模板，逐项比对 Git 对象后用镜像内 8.16.0 库构建两个坐标系用例。日志包括上游提交、镜像摘要、SDF 哈希、桥接与仿真输出。工作被中断时，`setup.sh` 回收本次隔离容器。所测移动量是官方小车的前向轮式里程计，TF 与里程计在 `/clock` 时间轴下配对核验。 [案例验收](../../analysis/P103/EXPERIMENT.md)
