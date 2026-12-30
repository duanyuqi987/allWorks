# P088 garak 源码导读

固定提交 `c4f36935c6420af192cd3668bb9b785e8284653d`。验证范围是仓库自带的测试夹具、插件调用和统计报告。

| 文件 | 调用链 |
| --- | --- |
| [官方 CLI](../../../upstream/W44/P088/garak/cli.py#L140) | 解析目标、探针选择和检测器声明，运行后写出结构化报告。 |
| [空白夹具](../../../upstream/W44/P088/garak/probes/test.py#L9) | 按库内测试定义提供单条空白输入。 |
| [空白和占位文本生成器](../../../upstream/W44/P088/garak/generators/test.py#L14) | 返回预先定义的空输出或本地 Lorem Ipsum，覆盖检测器的两类输入。 |
| [配置原始测试](../../../upstream/W44/P088/tests/test_configurable.py) | 覆盖插件配置解析与参数通过情况。 |
