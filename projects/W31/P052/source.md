# P052 源码学习记录

上游提交 c331e9ca30b539cb5104150cabd654b6d6cd011c。

- 命令行读入文件、模型、语言和线程数，按参数输出 JSON 与时间偏移。 [examples/cli/cli.cpp:997](https://github.com/ggml-org/whisper.cpp/blob/c331e9ca30b539cb5104150cabd654b6d6cd011c/examples/cli/cli.cpp#L997)

- GGML 解码核心在状态内保存段及 token 输出，C++ API 可读取音频时间戳。 [src/whisper.cpp:6974](https://github.com/ggml-org/whisper.cpp/blob/c331e9ca30b539cb5104150cabd654b6d6cd011c/src/whisper.cpp#L6974)

- 上游子集验证 UTF-8、缓冲加载与零样本路径。 [tests/CMakeLists.txt:116](https://github.com/ggml-org/whisper.cpp/blob/c331e9ca30b539cb5104150cabd654b6d6cd011c/tests/CMakeLists.txt#L116)
