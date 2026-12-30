# P126 CHAMP

W58，原记录 C05。CHAMP 用机身位姿、足端步态和逆运动学生成四足机器人的关节目标。固定上游提交是 `7f7d91724dc9cae43d5c3868821f4f8b79877d1a`，其运动学子模块为 `libchamp` 的 `5572f50532d197c840db2fd283b84f3e1fdb4648`。 [官方仓库](https://github.com/chvmp/champ/tree/7f7d91724dc9cae43d5c3868821f4f8b79877d1a) · [源码导读](SOURCE_MAP.md)

本轮在隔离的 ROS 1 容器中运行原版控制节点和默认 CHAMP 模型，检查十二关节步态及归零。另以固定步长直接运行 libchamp 的正逆运动学和速度限制。 [环境](ENV.md) · [实验](EXPERIMENT.md) · [许可](LICENSE_REVIEW.md)

```bash
cd EmbodiedAI_OSS_Expansion_64
bash labs/P126/verify.sh all
```

各阶段将实际命令、提交、退出码和指标保存到 `runs/W58/P126`。 [逐阶段状态](status.md)
