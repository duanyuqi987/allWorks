# P088 garak 环境和复现

Ubuntu 22.04、Python 3.12、PyTorch 2.13.0 CPU。CPU 轮包按公开发布摘要取得，同版源码和 Python 依赖在独立环境冻结。

通过上游 CLI 选择内置 `test.Blank` 空白输入，将其交给内置空白生成器以及本地占位文本生成器。官方测试插件的空输出通过 `AnyOutput` 断言，报告统计为 1 通过、0 失败。课程对照产生非空占位文本，检测器恰好报告 1 次响应，脚本按预期交叉验收。上游配置与基础检测器测试 17 项通过。实验只涉及项目内置本机测试夹具与报告，不接入远端模型、业务目标或红队流程。

```bash
bash projects/W44/P088/verify.sh official
bash projects/W44/P088/verify.sh upstream-test
bash projects/W44/P088/verify.sh contract
```

## 本次验收证据

| 阶段 | 命令 | 输出 | 退出码 |
| --- | --- | --- | --- |
| 环境 | [命令](../../../runs/W44/P088/20261230T024440Z-env.xUdrnT/argv.sh) | [输出](../../../runs/W44/P088/20261230T024440Z-env.xUdrnT/python.txt) | [退出码](../../../runs/W44/P088/20261230T024440Z-env.xUdrnT/exit-code.txt) |
| 官方案例 | [命令](../../../runs/W44/P088/20261230T025703Z-official.zTyttu/argv.sh) | [输出](../../../runs/W44/P088/20261230T025703Z-official.zTyttu/metrics.json) | [退出码](../../../runs/W44/P088/20261230T025703Z-official.zTyttu/exit-code.txt) |
| 上游测试 | [命令](../../../runs/W44/P088/20261230T024940Z-upstream-test.ZYmi3l/argv.sh) | [输出](../../../runs/W44/P088/20261230T024940Z-upstream-test.ZYmi3l/stdout.log) | [退出码](../../../runs/W44/P088/20261230T024940Z-upstream-test.ZYmi3l/exit-code.txt) |
| 课程断言 | [命令](../../../runs/W44/P088/20261230T025346Z-contract.S0xQoV/argv.sh) | [输出](../../../runs/W44/P088/20261230T025346Z-contract.S0xQoV/metrics.json) | [退出码](../../../runs/W44/P088/20261230T025346Z-contract.S0xQoV/exit-code.txt) |
