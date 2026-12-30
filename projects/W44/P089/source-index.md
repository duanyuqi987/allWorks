# P089 上游源码索引

课程周次 W44。真实提交为 15b41af8dd509410adedaa17012ab16168fdcf3a，Git 树有 5917 条文件或子模块记录。

[固定提交](https://github.com/promptfoo/promptfoo/tree/15b41af8dd509410adedaa17012ab16168fdcf3a) · [课程阅读要求](../../../inputs/EmbodiedAI_95_Labs_48Weeks/weeks/W44/P089_promptfoo/SOURCE_MAP.md)

以下入口来自该提交的文件树。调用链、可运行用例与测试结果见各项目验收记录。

## 课程提及路径

- [src/cache.ts](https://github.com/promptfoo/promptfoo/blob/15b41af8dd509410adedaa17012ab16168fdcf3a/src/cache.ts)
- [src/cliState.ts](https://github.com/promptfoo/promptfoo/blob/15b41af8dd509410adedaa17012ab16168fdcf3a/src/cliState.ts)
- [src/configTypes.ts](https://github.com/promptfoo/promptfoo/blob/15b41af8dd509410adedaa17012ab16168fdcf3a/src/configTypes.ts)
- [src/constants.ts](https://github.com/promptfoo/promptfoo/blob/15b41af8dd509410adedaa17012ab16168fdcf3a/src/constants.ts)
- [src/contracts.ts](https://github.com/promptfoo/promptfoo/blob/15b41af8dd509410adedaa17012ab16168fdcf3a/src/contracts.ts)
- [src/csv.ts](https://github.com/promptfoo/promptfoo/blob/15b41af8dd509410adedaa17012ab16168fdcf3a/src/csv.ts)
- [src/entrypoint.ts](https://github.com/promptfoo/promptfoo/blob/15b41af8dd509410adedaa17012ab16168fdcf3a/src/entrypoint.ts)
- [src/envars.ts](https://github.com/promptfoo/promptfoo/blob/15b41af8dd509410adedaa17012ab16168fdcf3a/src/envars.ts)
- [src/envOverrides.ts](https://github.com/promptfoo/promptfoo/blob/15b41af8dd509410adedaa17012ab16168fdcf3a/src/envOverrides.ts)
- [src/esm.ts](https://github.com/promptfoo/promptfoo/blob/15b41af8dd509410adedaa17012ab16168fdcf3a/src/esm.ts)
- [src/evaluate.ts](https://github.com/promptfoo/promptfoo/blob/15b41af8dd509410adedaa17012ab16168fdcf3a/src/evaluate.ts)
- [src/evaluatorHelpers.ts](https://github.com/promptfoo/promptfoo/blob/15b41af8dd509410adedaa17012ab16168fdcf3a/src/evaluatorHelpers.ts)

本类识别 1730 条。

## 依赖与许可证

- [Dockerfile](https://github.com/promptfoo/promptfoo/blob/15b41af8dd509410adedaa17012ab16168fdcf3a/Dockerfile)
- [LICENSE](https://github.com/promptfoo/promptfoo/blob/15b41af8dd509410adedaa17012ab16168fdcf3a/LICENSE)
- [package.json](https://github.com/promptfoo/promptfoo/blob/15b41af8dd509410adedaa17012ab16168fdcf3a/package.json)
- [README.md](https://github.com/promptfoo/promptfoo/blob/15b41af8dd509410adedaa17012ab16168fdcf3a/README.md)

本类识别 4 条。

## 官方示例线索

- [.github/scripts/examples.py](https://github.com/promptfoo/promptfoo/blob/15b41af8dd509410adedaa17012ab16168fdcf3a/.github/scripts/examples.py)
- [examples/compare-claude-vs-gpt-image/prompt.js](https://github.com/promptfoo/promptfoo/blob/15b41af8dd509410adedaa17012ab16168fdcf3a/examples/compare-claude-vs-gpt-image/prompt.js)
- [examples/compare-claude-vs-gpt-image/prompt.py](https://github.com/promptfoo/promptfoo/blob/15b41af8dd509410adedaa17012ab16168fdcf3a/examples/compare-claude-vs-gpt-image/prompt.py)
- [examples/config-custom-prompt-function/prompt_chat.js](https://github.com/promptfoo/promptfoo/blob/15b41af8dd509410adedaa17012ab16168fdcf3a/examples/config-custom-prompt-function/prompt_chat.js)
- [examples/config-custom-prompt-function/prompt_chat.ts](https://github.com/promptfoo/promptfoo/blob/15b41af8dd509410adedaa17012ab16168fdcf3a/examples/config-custom-prompt-function/prompt_chat.ts)
- [examples/config-custom-prompt-function/prompt_config.js](https://github.com/promptfoo/promptfoo/blob/15b41af8dd509410adedaa17012ab16168fdcf3a/examples/config-custom-prompt-function/prompt_config.js)
- [examples/config-custom-prompt-function/prompt_config.py](https://github.com/promptfoo/promptfoo/blob/15b41af8dd509410adedaa17012ab16168fdcf3a/examples/config-custom-prompt-function/prompt_config.py)
- [examples/config-custom-prompt-function/prompt_multiple.js](https://github.com/promptfoo/promptfoo/blob/15b41af8dd509410adedaa17012ab16168fdcf3a/examples/config-custom-prompt-function/prompt_multiple.js)
- [examples/config-custom-prompt-function/prompt_python.py](https://github.com/promptfoo/promptfoo/blob/15b41af8dd509410adedaa17012ab16168fdcf3a/examples/config-custom-prompt-function/prompt_python.py)
- [examples/config-custom-prompt-function/prompt_string.js](https://github.com/promptfoo/promptfoo/blob/15b41af8dd509410adedaa17012ab16168fdcf3a/examples/config-custom-prompt-function/prompt_string.js)
- [examples/config-dynamic-var/load_prompt.js](https://github.com/promptfoo/promptfoo/blob/15b41af8dd509410adedaa17012ab16168fdcf3a/examples/config-dynamic-var/load_prompt.js)
- [examples/config-dynamic-var/load_prompt.py](https://github.com/promptfoo/promptfoo/blob/15b41af8dd509410adedaa17012ab16168fdcf3a/examples/config-dynamic-var/load_prompt.py)

本类识别 245 条。

## 测试与持续集成线索

- [test/blockNoVerify.test.ts](https://github.com/promptfoo/promptfoo/blob/15b41af8dd509410adedaa17012ab16168fdcf3a/test/blockNoVerify.test.ts)
- [test/cache.prepared-response.test.ts](https://github.com/promptfoo/promptfoo/blob/15b41af8dd509410adedaa17012ab16168fdcf3a/test/cache.prepared-response.test.ts)
- [test/cache.request-signal.test.ts](https://github.com/promptfoo/promptfoo/blob/15b41af8dd509410adedaa17012ab16168fdcf3a/test/cache.request-signal.test.ts)
- [test/cache.retry-cancellation.test.ts](https://github.com/promptfoo/promptfoo/blob/15b41af8dd509410adedaa17012ab16168fdcf3a/test/cache.retry-cancellation.test.ts)
- [test/cache.storage.test.ts](https://github.com/promptfoo/promptfoo/blob/15b41af8dd509410adedaa17012ab16168fdcf3a/test/cache.storage.test.ts)
- [test/cache.test.ts](https://github.com/promptfoo/promptfoo/blob/15b41af8dd509410adedaa17012ab16168fdcf3a/test/cache.test.ts)
- [test/cacheModuleScope.test.ts](https://github.com/promptfoo/promptfoo/blob/15b41af8dd509410adedaa17012ab16168fdcf3a/test/cacheModuleScope.test.ts)
- [test/cliState.basePath.test.ts](https://github.com/promptfoo/promptfoo/blob/15b41af8dd509410adedaa17012ab16168fdcf3a/test/cliState.basePath.test.ts)
- [test/config-schema.test.ts](https://github.com/promptfoo/promptfoo/blob/15b41af8dd509410adedaa17012ab16168fdcf3a/test/config-schema.test.ts)
- [test/constants.test.ts](https://github.com/promptfoo/promptfoo/blob/15b41af8dd509410adedaa17012ab16168fdcf3a/test/constants.test.ts)
- [test/csv.test.ts](https://github.com/promptfoo/promptfoo/blob/15b41af8dd509410adedaa17012ab16168fdcf3a/test/csv.test.ts)
- [test/entrypoint.test.ts](https://github.com/promptfoo/promptfoo/blob/15b41af8dd509410adedaa17012ab16168fdcf3a/test/entrypoint.test.ts)

本类识别 1093 条。
