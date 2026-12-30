# P102 复跑入口

L0 用系统 Python 运行标准库断言。L1 需将上游 R2025a Linux x86_64 便携包解压至 `envs/P102/R2025a/webots`，并具备 `requirements.lock` 锁定的本地 Jammy 镜像。L1 使用独立容器和 Xvfb 虚拟显示。

```bash
cd /media/ps/lanyuebot/ThirdWorks/allWorks/EmbodiedAI_OSS_Expansion_64
sha256sum --check envs/P102/R2025a/archive.sha256
```

```bash
cd /media/ps/lanyuebot/ThirdWorks/allWorks/EmbodiedAI_OSS_Expansion_64
bash scripts/run-check.sh P102 offline 25 -- /usr/bin/python3 -m unittest discover -v
bash scripts/run-check.sh P102 offline 25 -- /usr/bin/python3 demo.py
bash scripts/run-check.sh P102 env 45 -- bash setup.sh env
bash scripts/run-check.sh P102 official 45 -- bash setup.sh official
bash scripts/run-check.sh P102 upstream-test 75 -- bash setup.sh upstream-test
bash scripts/run-check.sh P102 contract 90 -- bash setup.sh lab
```

官方样例和上游测试读取 `cache/P102/source-c6793d8f7230a311c4bc2a3101d9f1a8bc0aa01b` 下的同版 PROTO 和测试源，运行前逐一比对 Git 对象。课程输出目录包含 `odometry.csv` 和 `metrics.json`，其中 CSV 对齐时间、编码器角度、参考位姿、无噪声里程计与加噪里程计。 [案例验收](../../analysis/P102/EXPERIMENT.md)
