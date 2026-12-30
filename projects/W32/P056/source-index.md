# P056 上游源码索引

课程周次 W32。真实提交为 b20d25c0039729d5377509de1e1cd3fb6fe7e910，Git 树有 5399 条文件或子模块记录。

[固定提交](https://github.com/ggml-org/llama.cpp/tree/b20d25c0039729d5377509de1e1cd3fb6fe7e910) · [课程阅读要求](../../../inputs/EmbodiedAI_95_Labs_48Weeks/weeks/W32/P056_llama_cpp/SOURCE_MAP.md)

以下入口来自该提交的文件树。调用链、可运行用例与测试结果见各项目验收记录。

## 课程提及路径

- [ggml/.gitignore](https://github.com/ggml-org/llama.cpp/blob/b20d25c0039729d5377509de1e1cd3fb6fe7e910/ggml/.gitignore)
- [ggml/CMakeLists.txt](https://github.com/ggml-org/llama.cpp/blob/b20d25c0039729d5377509de1e1cd3fb6fe7e910/ggml/CMakeLists.txt)
- [include/llama.h](https://github.com/ggml-org/llama.cpp/blob/b20d25c0039729d5377509de1e1cd3fb6fe7e910/include/llama.h)
- [src/CMakeLists.txt](https://github.com/ggml-org/llama.cpp/blob/b20d25c0039729d5377509de1e1cd3fb6fe7e910/src/CMakeLists.txt)
- [src/llama-adapter.cpp](https://github.com/ggml-org/llama.cpp/blob/b20d25c0039729d5377509de1e1cd3fb6fe7e910/src/llama-adapter.cpp)
- [src/llama-adapter.h](https://github.com/ggml-org/llama.cpp/blob/b20d25c0039729d5377509de1e1cd3fb6fe7e910/src/llama-adapter.h)
- [src/llama-arch.cpp](https://github.com/ggml-org/llama.cpp/blob/b20d25c0039729d5377509de1e1cd3fb6fe7e910/src/llama-arch.cpp)
- [src/llama-arch.h](https://github.com/ggml-org/llama.cpp/blob/b20d25c0039729d5377509de1e1cd3fb6fe7e910/src/llama-arch.h)
- [src/llama-batch.cpp](https://github.com/ggml-org/llama.cpp/blob/b20d25c0039729d5377509de1e1cd3fb6fe7e910/src/llama-batch.cpp)
- [src/llama-batch.h](https://github.com/ggml-org/llama.cpp/blob/b20d25c0039729d5377509de1e1cd3fb6fe7e910/src/llama-batch.h)
- [src/llama-chat.cpp](https://github.com/ggml-org/llama.cpp/blob/b20d25c0039729d5377509de1e1cd3fb6fe7e910/src/llama-chat.cpp)
- [src/llama-chat.h](https://github.com/ggml-org/llama.cpp/blob/b20d25c0039729d5377509de1e1cd3fb6fe7e910/src/llama-chat.h)

本类识别 2344 条。

## 依赖与许可证

- [CMakeLists.txt](https://github.com/ggml-org/llama.cpp/blob/b20d25c0039729d5377509de1e1cd3fb6fe7e910/CMakeLists.txt)
- [LICENSE](https://github.com/ggml-org/llama.cpp/blob/b20d25c0039729d5377509de1e1cd3fb6fe7e910/LICENSE)
- [Makefile](https://github.com/ggml-org/llama.cpp/blob/b20d25c0039729d5377509de1e1cd3fb6fe7e910/Makefile)
- [pyproject.toml](https://github.com/ggml-org/llama.cpp/blob/b20d25c0039729d5377509de1e1cd3fb6fe7e910/pyproject.toml)
- [README.md](https://github.com/ggml-org/llama.cpp/blob/b20d25c0039729d5377509de1e1cd3fb6fe7e910/README.md)
- [requirements.txt](https://github.com/ggml-org/llama.cpp/blob/b20d25c0039729d5377509de1e1cd3fb6fe7e910/requirements.txt)

本类识别 6 条。

## 官方示例线索

- [examples/convert_legacy_llama.py](https://github.com/ggml-org/llama.cpp/blob/b20d25c0039729d5377509de1e1cd3fb6fe7e910/examples/convert_legacy_llama.py)
- [examples/batched/batched.cpp](https://github.com/ggml-org/llama.cpp/blob/b20d25c0039729d5377509de1e1cd3fb6fe7e910/examples/batched/batched.cpp)
- [examples/convert-llama2c-to-ggml/convert-llama2c-to-ggml.cpp](https://github.com/ggml-org/llama.cpp/blob/b20d25c0039729d5377509de1e1cd3fb6fe7e910/examples/convert-llama2c-to-ggml/convert-llama2c-to-ggml.cpp)
- [examples/debug/debug.cpp](https://github.com/ggml-org/llama.cpp/blob/b20d25c0039729d5377509de1e1cd3fb6fe7e910/examples/debug/debug.cpp)
- [examples/deprecation-warning/deprecation-warning.cpp](https://github.com/ggml-org/llama.cpp/blob/b20d25c0039729d5377509de1e1cd3fb6fe7e910/examples/deprecation-warning/deprecation-warning.cpp)
- [examples/diffusion/diffusion-cli.cpp](https://github.com/ggml-org/llama.cpp/blob/b20d25c0039729d5377509de1e1cd3fb6fe7e910/examples/diffusion/diffusion-cli.cpp)
- [examples/diffusion/diffusion.cpp](https://github.com/ggml-org/llama.cpp/blob/b20d25c0039729d5377509de1e1cd3fb6fe7e910/examples/diffusion/diffusion.cpp)
- [examples/diffusion/diffusion.h](https://github.com/ggml-org/llama.cpp/blob/b20d25c0039729d5377509de1e1cd3fb6fe7e910/examples/diffusion/diffusion.h)
- [examples/embedding/embedding.cpp](https://github.com/ggml-org/llama.cpp/blob/b20d25c0039729d5377509de1e1cd3fb6fe7e910/examples/embedding/embedding.cpp)
- [examples/eval-callback/eval-callback.cpp](https://github.com/ggml-org/llama.cpp/blob/b20d25c0039729d5377509de1e1cd3fb6fe7e910/examples/eval-callback/eval-callback.cpp)
- [examples/gen-docs/gen-docs.cpp](https://github.com/ggml-org/llama.cpp/blob/b20d25c0039729d5377509de1e1cd3fb6fe7e910/examples/gen-docs/gen-docs.cpp)
- [examples/gguf-hash/gguf-hash.cpp](https://github.com/ggml-org/llama.cpp/blob/b20d25c0039729d5377509de1e1cd3fb6fe7e910/examples/gguf-hash/gguf-hash.cpp)

本类识别 108 条。

## 测试与持续集成线索

- [tests/backend-feature.h](https://github.com/ggml-org/llama.cpp/blob/b20d25c0039729d5377509de1e1cd3fb6fe7e910/tests/backend-feature.h)
- [tests/gguf-model-data.cpp](https://github.com/ggml-org/llama.cpp/blob/b20d25c0039729d5377509de1e1cd3fb6fe7e910/tests/gguf-model-data.cpp)
- [tests/gguf-model-data.h](https://github.com/ggml-org/llama.cpp/blob/b20d25c0039729d5377509de1e1cd3fb6fe7e910/tests/gguf-model-data.h)
- [tests/test-alloc.cpp](https://github.com/ggml-org/llama.cpp/blob/b20d25c0039729d5377509de1e1cd3fb6fe7e910/tests/test-alloc.cpp)
- [tests/test-arg-parser.cpp](https://github.com/ggml-org/llama.cpp/blob/b20d25c0039729d5377509de1e1cd3fb6fe7e910/tests/test-arg-parser.cpp)
- [tests/test-autorelease.cpp](https://github.com/ggml-org/llama.cpp/blob/b20d25c0039729d5377509de1e1cd3fb6fe7e910/tests/test-autorelease.cpp)
- [tests/test-backend-allreduce.cpp](https://github.com/ggml-org/llama.cpp/blob/b20d25c0039729d5377509de1e1cd3fb6fe7e910/tests/test-backend-allreduce.cpp)
- [tests/test-backend-sampler.cpp](https://github.com/ggml-org/llama.cpp/blob/b20d25c0039729d5377509de1e1cd3fb6fe7e910/tests/test-backend-sampler.cpp)
- [tests/test-backend-sched.cpp](https://github.com/ggml-org/llama.cpp/blob/b20d25c0039729d5377509de1e1cd3fb6fe7e910/tests/test-backend-sched.cpp)
- [tests/test-backend-tensor.cpp](https://github.com/ggml-org/llama.cpp/blob/b20d25c0039729d5377509de1e1cd3fb6fe7e910/tests/test-backend-tensor.cpp)
- [tests/test-barrier.cpp](https://github.com/ggml-org/llama.cpp/blob/b20d25c0039729d5377509de1e1cd3fb6fe7e910/tests/test-barrier.cpp)
- [tests/test-batch-alloc.cpp](https://github.com/ggml-org/llama.cpp/blob/b20d25c0039729d5377509de1e1cd3fb6fe7e910/tests/test-batch-alloc.cpp)

本类识别 495 条。
