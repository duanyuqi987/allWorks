# W07 P043 逐仓验收

提交 `82e02e8029753ad4ef13cf06be7f4fc5facdda4d`。 [上游仓库](https://github.com/facebookresearch/co-tracker)

案例环境为 CPU。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码 | 通过 | [checkout.json](../../../projects/W07/P043/checkout.json) |
| 环境 | 通过 | [pip-freeze.txt](../../../runs/W07/P043/20261229T095749Z-env.0etuDK/pip-freeze.txt) · [exit-code.txt](../../../runs/W07/P043/20261229T095749Z-env.0etuDK/exit-code.txt) |
| 源码分析 | 通过 | [source.md](../../../projects/W07/P043/source.md) |
| 官方案例 | 通过 | [stdout.log](../../../runs/W07/P043/20261229T100130Z-official.sDyN1u/stdout.log) · [inputs.sha256](../../../runs/W07/P043/20261229T100130Z-official.sDyN1u/inputs.sha256) · [exit-code.txt](../../../runs/W07/P043/20261229T100130Z-official.sDyN1u/exit-code.txt) |
| 上游测试 | 通过 | [stderr.log](../../../runs/W07/P043/20261229T100135Z-upstream-test.7aGNmn/stderr.log) · [exit-code.txt](../../../runs/W07/P043/20261229T100135Z-upstream-test.7aGNmn/exit-code.txt) |
| 课程自动化 | 通过 | [stderr.log](../../../runs/W07/P043/20261229T100136Z-contract.UoKHCp/stderr.log) · [exit-code.txt](../../../runs/W07/P043/20261229T100136Z-contract.UoKHCp/exit-code.txt) |

[源码索引](source-index.md) · [调用链说明](source.md) · [复跑步骤与实测结果](reproduction.md) · [环境和输入锁](lock.json)

- P043 官方苹果录像前 16 帧、36 个查询点，可见比例 0.8420。上游 2 项和课程 2 项断言通过。
