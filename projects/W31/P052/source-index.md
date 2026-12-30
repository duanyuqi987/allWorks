# P052 上游源码索引

课程周次 W31。真实提交为 c331e9ca30b539cb5104150cabd654b6d6cd011c，Git 树有 2340 条文件或子模块记录。

[固定提交](https://github.com/ggml-org/whisper.cpp/tree/c331e9ca30b539cb5104150cabd654b6d6cd011c) · [课程阅读要求](../../../inputs/EmbodiedAI_95_Labs_48Weeks/weeks/W31/P052_whisper_cpp/SOURCE_MAP.md)

以下入口来自该提交的文件树。调用链、可运行用例与测试结果见各项目验收记录。

## 课程提及路径

- [ggml/.gitignore](https://github.com/ggml-org/whisper.cpp/blob/c331e9ca30b539cb5104150cabd654b6d6cd011c/ggml/.gitignore)
- [ggml/CMakeLists.txt](https://github.com/ggml-org/whisper.cpp/blob/c331e9ca30b539cb5104150cabd654b6d6cd011c/ggml/CMakeLists.txt)
- [include/whisper.h](https://github.com/ggml-org/whisper.cpp/blob/c331e9ca30b539cb5104150cabd654b6d6cd011c/include/whisper.h)
- [src/whisper.cpp](https://github.com/ggml-org/whisper.cpp/blob/c331e9ca30b539cb5104150cabd654b6d6cd011c/src/whisper.cpp)
- [examples/cli/cli.cpp](https://github.com/ggml-org/whisper.cpp/blob/c331e9ca30b539cb5104150cabd654b6d6cd011c/examples/cli/cli.cpp)
- [examples/cli/CMakeLists.txt](https://github.com/ggml-org/whisper.cpp/blob/c331e9ca30b539cb5104150cabd654b6d6cd011c/examples/cli/CMakeLists.txt)
- [examples/cli/README.md](https://github.com/ggml-org/whisper.cpp/blob/c331e9ca30b539cb5104150cabd654b6d6cd011c/examples/cli/README.md)
- [ggml/cmake/common.cmake](https://github.com/ggml-org/whisper.cpp/blob/c331e9ca30b539cb5104150cabd654b6d6cd011c/ggml/cmake/common.cmake)
- [ggml/cmake/FindNCCL.cmake](https://github.com/ggml-org/whisper.cpp/blob/c331e9ca30b539cb5104150cabd654b6d6cd011c/ggml/cmake/FindNCCL.cmake)
- [ggml/cmake/ggml-config.cmake.in](https://github.com/ggml-org/whisper.cpp/blob/c331e9ca30b539cb5104150cabd654b6d6cd011c/ggml/cmake/ggml-config.cmake.in)
- [ggml/cmake/GitVars.cmake](https://github.com/ggml-org/whisper.cpp/blob/c331e9ca30b539cb5104150cabd654b6d6cd011c/ggml/cmake/GitVars.cmake)
- [ggml/include/ggml-alloc.h](https://github.com/ggml-org/whisper.cpp/blob/c331e9ca30b539cb5104150cabd654b6d6cd011c/ggml/include/ggml-alloc.h)

本类识别 1721 条。

## 依赖与许可证

- [CMakeLists.txt](https://github.com/ggml-org/whisper.cpp/blob/c331e9ca30b539cb5104150cabd654b6d6cd011c/CMakeLists.txt)
- [LICENSE](https://github.com/ggml-org/whisper.cpp/blob/c331e9ca30b539cb5104150cabd654b6d6cd011c/LICENSE)
- [Makefile](https://github.com/ggml-org/whisper.cpp/blob/c331e9ca30b539cb5104150cabd654b6d6cd011c/Makefile)
- [README.md](https://github.com/ggml-org/whisper.cpp/blob/c331e9ca30b539cb5104150cabd654b6d6cd011c/README.md)
- [README_sycl.md](https://github.com/ggml-org/whisper.cpp/blob/c331e9ca30b539cb5104150cabd654b6d6cd011c/README_sycl.md)

本类识别 5 条。

## 官方示例线索

- [examples/coi-serviceworker.js](https://github.com/ggml-org/whisper.cpp/blob/c331e9ca30b539cb5104150cabd654b6d6cd011c/examples/coi-serviceworker.js)
- [examples/common-ggml.cpp](https://github.com/ggml-org/whisper.cpp/blob/c331e9ca30b539cb5104150cabd654b6d6cd011c/examples/common-ggml.cpp)
- [examples/common-ggml.h](https://github.com/ggml-org/whisper.cpp/blob/c331e9ca30b539cb5104150cabd654b6d6cd011c/examples/common-ggml.h)
- [examples/common-sdl.cpp](https://github.com/ggml-org/whisper.cpp/blob/c331e9ca30b539cb5104150cabd654b6d6cd011c/examples/common-sdl.cpp)
- [examples/common-sdl.h](https://github.com/ggml-org/whisper.cpp/blob/c331e9ca30b539cb5104150cabd654b6d6cd011c/examples/common-sdl.h)
- [examples/common-whisper.cpp](https://github.com/ggml-org/whisper.cpp/blob/c331e9ca30b539cb5104150cabd654b6d6cd011c/examples/common-whisper.cpp)
- [examples/common-whisper.h](https://github.com/ggml-org/whisper.cpp/blob/c331e9ca30b539cb5104150cabd654b6d6cd011c/examples/common-whisper.h)
- [examples/common.cpp](https://github.com/ggml-org/whisper.cpp/blob/c331e9ca30b539cb5104150cabd654b6d6cd011c/examples/common.cpp)
- [examples/common.h](https://github.com/ggml-org/whisper.cpp/blob/c331e9ca30b539cb5104150cabd654b6d6cd011c/examples/common.h)
- [examples/ffmpeg-transcode.cpp](https://github.com/ggml-org/whisper.cpp/blob/c331e9ca30b539cb5104150cabd654b6d6cd011c/examples/ffmpeg-transcode.cpp)
- [examples/generate-karaoke.sh](https://github.com/ggml-org/whisper.cpp/blob/c331e9ca30b539cb5104150cabd654b6d6cd011c/examples/generate-karaoke.sh)
- [examples/grammar-parser.cpp](https://github.com/ggml-org/whisper.cpp/blob/c331e9ca30b539cb5104150cabd654b6d6cd011c/examples/grammar-parser.cpp)

本类识别 97 条。

## 测试与持续集成线索

- [tests/parakeet-verification.h](https://github.com/ggml-org/whisper.cpp/blob/c331e9ca30b539cb5104150cabd654b6d6cd011c/tests/parakeet-verification.h)
- [tests/run-tests.sh](https://github.com/ggml-org/whisper.cpp/blob/c331e9ca30b539cb5104150cabd654b6d6cd011c/tests/run-tests.sh)
- [tests/test-c.c](https://github.com/ggml-org/whisper.cpp/blob/c331e9ca30b539cb5104150cabd654b6d6cd011c/tests/test-c.c)
- [tests/test-common-utf8.cpp](https://github.com/ggml-org/whisper.cpp/blob/c331e9ca30b539cb5104150cabd654b6d6cd011c/tests/test-common-utf8.cpp)
- [tests/test-parakeet-full.cpp](https://github.com/ggml-org/whisper.cpp/blob/c331e9ca30b539cb5104150cabd654b6d6cd011c/tests/test-parakeet-full.cpp)
- [tests/test-parakeet.cpp](https://github.com/ggml-org/whisper.cpp/blob/c331e9ca30b539cb5104150cabd654b6d6cd011c/tests/test-parakeet.cpp)
- [tests/test-vad-full.cpp](https://github.com/ggml-org/whisper.cpp/blob/c331e9ca30b539cb5104150cabd654b6d6cd011c/tests/test-vad-full.cpp)
- [tests/test-vad.cpp](https://github.com/ggml-org/whisper.cpp/blob/c331e9ca30b539cb5104150cabd654b6d6cd011c/tests/test-vad.cpp)
- [tests/test-whisper-buffer-loader.cpp](https://github.com/ggml-org/whisper.cpp/blob/c331e9ca30b539cb5104150cabd654b6d6cd011c/tests/test-whisper-buffer-loader.cpp)
- [tests/test-whisper-lang-detect-abort.cpp](https://github.com/ggml-org/whisper.cpp/blob/c331e9ca30b539cb5104150cabd654b6d6cd011c/tests/test-whisper-lang-detect-abort.cpp)
- [tests/test-whisper-zero-samples.cpp](https://github.com/ggml-org/whisper.cpp/blob/c331e9ca30b539cb5104150cabd654b6d6cd011c/tests/test-whisper-zero-samples.cpp)
- [tests/test-whisper.js](https://github.com/ggml-org/whisper.cpp/blob/c331e9ca30b539cb5104150cabd654b6d6cd011c/tests/test-whisper.js)

本类识别 47 条。
