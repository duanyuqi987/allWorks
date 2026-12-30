# P056 源码学习记录

上游提交 b20d25c0039729d5377509de1e1cd3fb6fe7e910。

- CLI 负责解析上下文预算、模型和对话选项。 [tools/cli/cli.cpp:1](https://github.com/ggml-org/llama.cpp/blob/b20d25c0039729d5377509de1e1cd3fb6fe7e910/tools/cli/cli.cpp#L1)

- 当前构建将 CLI 和服务共用的逻辑聚合在同一个 CMake 构建选项下。 [tools/CMakeLists.txt:27](https://github.com/ggml-org/llama.cpp/blob/b20d25c0039729d5377509de1e1cd3fb6fe7e910/tools/CMakeLists.txt#L27)

- 上游采样器和约束语法解析构建后用 ctest 单独运行。 [tests/CMakeLists.txt:189](https://github.com/ggml-org/llama.cpp/blob/b20d25c0039729d5377509de1e1cd3fb6fe7e910/tests/CMakeLists.txt#L189)
