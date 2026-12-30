# P101 Isaac Sim

W50，原始条目 A06。仓库数字 ID 为 `992179916`。Isaac Sim 用 USD 表达场景，借助 Kit 托管物理、传感器、渲染和扩展。P017 Isaac Lab 在其上组织训练环境、任务和策略接口。 [项目索引](../../inventory/project_index.csv) · [P017 源码导读](../../../projects/W14/P017/source.md)

本轮用固定 `v6.3.0` 提交中的原版 Hello World 验证 Kit 启动，再以本地公开可复现参数运行自主构建的落体场景。当前 Isaac Sim 运行包为 `4.5.0.0`。 [源码导读](SOURCE_MAP.md) · [环境](ENV.md) · [实验](EXPERIMENT.md) · [许可](LICENSE_REVIEW.md)

```bash
cd EmbodiedAI_OSS_Expansion_64
bash labs/P101/verify.sh all
```

每阶段将命令、固定提交、退出码和日志写入独立运行目录。 [逐阶段状态](status.md)
