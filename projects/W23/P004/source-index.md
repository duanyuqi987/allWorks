# P004 上游源码索引

课程周次 W23。真实提交为 2f0d231b12543fce8f1af7d49cadb72b33b456f0，Git 树有 15332 条文件或子模块记录。

[固定提交](https://github.com/iNavFlight/inav/tree/2f0d231b12543fce8f1af7d49cadb72b33b456f0) · [课程阅读要求](../../../inputs/EmbodiedAI_95_Labs_48Weeks/weeks/W23/P004_inav/SOURCE_MAP.md)

以下入口来自该提交的文件树。调用链、可运行用例与测试结果见各项目验收记录。

## 课程提及路径

- [src/main/flight/adaptive_filter.c](https://github.com/iNavFlight/inav/blob/2f0d231b12543fce8f1af7d49cadb72b33b456f0/src/main/flight/adaptive_filter.c)
- [src/main/flight/adaptive_filter.h](https://github.com/iNavFlight/inav/blob/2f0d231b12543fce8f1af7d49cadb72b33b456f0/src/main/flight/adaptive_filter.h)
- [src/main/flight/dynamic_gyro_notch.c](https://github.com/iNavFlight/inav/blob/2f0d231b12543fce8f1af7d49cadb72b33b456f0/src/main/flight/dynamic_gyro_notch.c)
- [src/main/flight/dynamic_gyro_notch.h](https://github.com/iNavFlight/inav/blob/2f0d231b12543fce8f1af7d49cadb72b33b456f0/src/main/flight/dynamic_gyro_notch.h)
- [src/main/flight/dynamic_lpf.c](https://github.com/iNavFlight/inav/blob/2f0d231b12543fce8f1af7d49cadb72b33b456f0/src/main/flight/dynamic_lpf.c)
- [src/main/flight/dynamic_lpf.h](https://github.com/iNavFlight/inav/blob/2f0d231b12543fce8f1af7d49cadb72b33b456f0/src/main/flight/dynamic_lpf.h)
- [src/main/flight/ez_tune.c](https://github.com/iNavFlight/inav/blob/2f0d231b12543fce8f1af7d49cadb72b33b456f0/src/main/flight/ez_tune.c)
- [src/main/flight/ez_tune.h](https://github.com/iNavFlight/inav/blob/2f0d231b12543fce8f1af7d49cadb72b33b456f0/src/main/flight/ez_tune.h)
- [src/main/flight/failsafe.c](https://github.com/iNavFlight/inav/blob/2f0d231b12543fce8f1af7d49cadb72b33b456f0/src/main/flight/failsafe.c)
- [src/main/flight/failsafe.h](https://github.com/iNavFlight/inav/blob/2f0d231b12543fce8f1af7d49cadb72b33b456f0/src/main/flight/failsafe.h)
- [src/main/flight/gyroanalyse.c](https://github.com/iNavFlight/inav/blob/2f0d231b12543fce8f1af7d49cadb72b33b456f0/src/main/flight/gyroanalyse.c)
- [src/main/flight/gyroanalyse.h](https://github.com/iNavFlight/inav/blob/2f0d231b12543fce8f1af7d49cadb72b33b456f0/src/main/flight/gyroanalyse.h)

本类识别 66 条。

## 依赖与许可证

- [CMakeLists.txt](https://github.com/iNavFlight/inav/blob/2f0d231b12543fce8f1af7d49cadb72b33b456f0/CMakeLists.txt)
- [Dockerfile](https://github.com/iNavFlight/inav/blob/2f0d231b12543fce8f1af7d49cadb72b33b456f0/Dockerfile)
- [LICENSE](https://github.com/iNavFlight/inav/blob/2f0d231b12543fce8f1af7d49cadb72b33b456f0/LICENSE)

本类识别 3 条。

## 官方示例线索

- [lib/main/STM32H7/Drivers/CMSIS/DSP/PythonWrapper/example.py](https://github.com/iNavFlight/inav/blob/2f0d231b12543fce8f1af7d49cadb72b33b456f0/lib/main/STM32H7/Drivers/CMSIS/DSP/PythonWrapper/example.py)
- [lib/main/STM32H7/Middlewares/Third_Party/LibJPEG/source/example.c](https://github.com/iNavFlight/inav/blob/2f0d231b12543fce8f1af7d49cadb72b33b456f0/lib/main/STM32H7/Middlewares/Third_Party/LibJPEG/source/example.c)
- [lib/main/STM32H7/Middlewares/Third_Party/OpenAMP/open-amp/apps/examples/echo/rpmsg-echo.c](https://github.com/iNavFlight/inav/blob/2f0d231b12543fce8f1af7d49cadb72b33b456f0/lib/main/STM32H7/Middlewares/Third_Party/OpenAMP/open-amp/apps/examples/echo/rpmsg-echo.c)
- [lib/main/STM32H7/Middlewares/Third_Party/OpenAMP/open-amp/apps/examples/echo/rpmsg-echo.h](https://github.com/iNavFlight/inav/blob/2f0d231b12543fce8f1af7d49cadb72b33b456f0/lib/main/STM32H7/Middlewares/Third_Party/OpenAMP/open-amp/apps/examples/echo/rpmsg-echo.h)
- [lib/main/STM32H7/Middlewares/Third_Party/OpenAMP/open-amp/apps/examples/echo/rpmsg-ping.c](https://github.com/iNavFlight/inav/blob/2f0d231b12543fce8f1af7d49cadb72b33b456f0/lib/main/STM32H7/Middlewares/Third_Party/OpenAMP/open-amp/apps/examples/echo/rpmsg-ping.c)
- [lib/main/STM32H7/Middlewares/Third_Party/OpenAMP/open-amp/apps/examples/load_fw/load_fw.c](https://github.com/iNavFlight/inav/blob/2f0d231b12543fce8f1af7d49cadb72b33b456f0/lib/main/STM32H7/Middlewares/Third_Party/OpenAMP/open-amp/apps/examples/load_fw/load_fw.c)
- [lib/main/STM32H7/Middlewares/Third_Party/OpenAMP/open-amp/apps/examples/load_fw/mem_image_store.c](https://github.com/iNavFlight/inav/blob/2f0d231b12543fce8f1af7d49cadb72b33b456f0/lib/main/STM32H7/Middlewares/Third_Party/OpenAMP/open-amp/apps/examples/load_fw/mem_image_store.c)
- [lib/main/STM32H7/Middlewares/Third_Party/OpenAMP/open-amp/apps/examples/load_fw/zynqmp_r5_lcm_rproc_example.c](https://github.com/iNavFlight/inav/blob/2f0d231b12543fce8f1af7d49cadb72b33b456f0/lib/main/STM32H7/Middlewares/Third_Party/OpenAMP/open-amp/apps/examples/load_fw/zynqmp_r5_lcm_rproc_example.c)
- [lib/main/STM32H7/Middlewares/Third_Party/OpenAMP/open-amp/apps/examples/matrix_multiply/matrix_multiply.c](https://github.com/iNavFlight/inav/blob/2f0d231b12543fce8f1af7d49cadb72b33b456f0/lib/main/STM32H7/Middlewares/Third_Party/OpenAMP/open-amp/apps/examples/matrix_multiply/matrix_multiply.c)
- [lib/main/STM32H7/Middlewares/Third_Party/OpenAMP/open-amp/apps/examples/matrix_multiply/matrix_multiply.h](https://github.com/iNavFlight/inav/blob/2f0d231b12543fce8f1af7d49cadb72b33b456f0/lib/main/STM32H7/Middlewares/Third_Party/OpenAMP/open-amp/apps/examples/matrix_multiply/matrix_multiply.h)
- [lib/main/STM32H7/Middlewares/Third_Party/OpenAMP/open-amp/apps/examples/matrix_multiply/matrix_multiplyd.c](https://github.com/iNavFlight/inav/blob/2f0d231b12543fce8f1af7d49cadb72b33b456f0/lib/main/STM32H7/Middlewares/Third_Party/OpenAMP/open-amp/apps/examples/matrix_multiply/matrix_multiplyd.c)
- [lib/main/STM32H7/Middlewares/Third_Party/OpenAMP/open-amp/apps/examples/rpc_demo/rpc_demo.c](https://github.com/iNavFlight/inav/blob/2f0d231b12543fce8f1af7d49cadb72b33b456f0/lib/main/STM32H7/Middlewares/Third_Party/OpenAMP/open-amp/apps/examples/rpc_demo/rpc_demo.c)

本类识别 49 条。

## 测试与持续集成线索

- [.github/workflows/ci-size-report.yml](https://github.com/iNavFlight/inav/blob/2f0d231b12543fce8f1af7d49cadb72b33b456f0/.github/workflows/ci-size-report.yml)
- [.github/workflows/ci.yml](https://github.com/iNavFlight/inav/blob/2f0d231b12543fce8f1af7d49cadb72b33b456f0/.github/workflows/ci.yml)
- [.github/workflows/cleanup-pr-test-builds-scheduled.yml](https://github.com/iNavFlight/inav/blob/2f0d231b12543fce8f1af7d49cadb72b33b456f0/.github/workflows/cleanup-pr-test-builds-scheduled.yml)
- [.github/workflows/cleanup-pr-test-builds.yml](https://github.com/iNavFlight/inav/blob/2f0d231b12543fce8f1af7d49cadb72b33b456f0/.github/workflows/cleanup-pr-test-builds.yml)
- [.github/workflows/docs.yml](https://github.com/iNavFlight/inav/blob/2f0d231b12543fce8f1af7d49cadb72b33b456f0/.github/workflows/docs.yml)
- [.github/workflows/msp.yml](https://github.com/iNavFlight/inav/blob/2f0d231b12543fce8f1af7d49cadb72b33b456f0/.github/workflows/msp.yml)
- [.github/workflows/nightly-build.yml](https://github.com/iNavFlight/inav/blob/2f0d231b12543fce8f1af7d49cadb72b33b456f0/.github/workflows/nightly-build.yml)
- [.github/workflows/non-code-change.yaml](https://github.com/iNavFlight/inav/blob/2f0d231b12543fce8f1af7d49cadb72b33b456f0/.github/workflows/non-code-change.yaml)
- [.github/workflows/pg-version-check-comment.yml](https://github.com/iNavFlight/inav/blob/2f0d231b12543fce8f1af7d49cadb72b33b456f0/.github/workflows/pg-version-check-comment.yml)
- [.github/workflows/pg-version-check.yml](https://github.com/iNavFlight/inav/blob/2f0d231b12543fce8f1af7d49cadb72b33b456f0/.github/workflows/pg-version-check.yml)
- [.github/workflows/pr-branch-suggestion.yml](https://github.com/iNavFlight/inav/blob/2f0d231b12543fce8f1af7d49cadb72b33b456f0/.github/workflows/pr-branch-suggestion.yml)
- [.github/workflows/pr-test-builds.yml](https://github.com/iNavFlight/inav/blob/2f0d231b12543fce8f1af7d49cadb72b33b456f0/.github/workflows/pr-test-builds.yml)

本类识别 193 条。
