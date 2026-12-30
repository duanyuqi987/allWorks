# P067 源码学习记录

上游提交 571736d35db0f0611f2faf90bc0703f2eb632670。

- 建立 specify 命令与实际包入口的对应关系。 [pyproject.toml:21](https://github.com/github/spec-kit/blob/571736d35db0f0611f2faf90bc0703f2eb632670/pyproject.toml#L21)

- 官方用法可选择代理集成，初始化文件写在指定新项目路径。 [README.md:83](https://github.com/github/spec-kit/blob/571736d35db0f0611f2faf90bc0703f2eb632670/README.md#L83)

- 上游测试验证模板编号，另外用已安装配置相关测试检查状态记录。 [tests/test_specify_template_numbering.py:26](https://github.com/github/spec-kit/blob/571736d35db0f0611f2faf90bc0703f2eb632670/tests/test_specify_template_numbering.py#L26)
