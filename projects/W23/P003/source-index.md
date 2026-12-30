# P003 上游源码索引

课程周次 W23。真实提交为 bd0a31fe2c9b3d4e1ee1aed291ba9da4394c2c13，Git 树有 4831 条文件或子模块记录。

[固定提交](https://github.com/betaflight/betaflight/tree/bd0a31fe2c9b3d4e1ee1aed291ba9da4394c2c13) · [课程阅读要求](../../../inputs/EmbodiedAI_95_Labs_48Weeks/weeks/W23/P003_betaflight/SOURCE_MAP.md)

以下入口来自该提交的文件树。调用链、可运行用例与测试结果见各项目验收记录。

## 课程提及路径

- [src/main/flight/alt_hold.h](https://github.com/betaflight/betaflight/blob/bd0a31fe2c9b3d4e1ee1aed291ba9da4394c2c13/src/main/flight/alt_hold.h)
- [src/main/flight/alt_hold_multirotor.c](https://github.com/betaflight/betaflight/blob/bd0a31fe2c9b3d4e1ee1aed291ba9da4394c2c13/src/main/flight/alt_hold_multirotor.c)
- [src/main/flight/alt_hold_multirotor.h](https://github.com/betaflight/betaflight/blob/bd0a31fe2c9b3d4e1ee1aed291ba9da4394c2c13/src/main/flight/alt_hold_multirotor.h)
- [src/main/flight/alt_hold_wing.c](https://github.com/betaflight/betaflight/blob/bd0a31fe2c9b3d4e1ee1aed291ba9da4394c2c13/src/main/flight/alt_hold_wing.c)
- [src/main/flight/alt_hold_wing.h](https://github.com/betaflight/betaflight/blob/bd0a31fe2c9b3d4e1ee1aed291ba9da4394c2c13/src/main/flight/alt_hold_wing.h)
- [src/main/flight/autopilot.h](https://github.com/betaflight/betaflight/blob/bd0a31fe2c9b3d4e1ee1aed291ba9da4394c2c13/src/main/flight/autopilot.h)
- [src/main/flight/autopilot_multirotor.c](https://github.com/betaflight/betaflight/blob/bd0a31fe2c9b3d4e1ee1aed291ba9da4394c2c13/src/main/flight/autopilot_multirotor.c)
- [src/main/flight/autopilot_multirotor.h](https://github.com/betaflight/betaflight/blob/bd0a31fe2c9b3d4e1ee1aed291ba9da4394c2c13/src/main/flight/autopilot_multirotor.h)
- [src/main/flight/autopilot_wing.c](https://github.com/betaflight/betaflight/blob/bd0a31fe2c9b3d4e1ee1aed291ba9da4394c2c13/src/main/flight/autopilot_wing.c)
- [src/main/flight/autopilot_wing.h](https://github.com/betaflight/betaflight/blob/bd0a31fe2c9b3d4e1ee1aed291ba9da4394c2c13/src/main/flight/autopilot_wing.h)
- [src/main/flight/dyn_notch_filter.c](https://github.com/betaflight/betaflight/blob/bd0a31fe2c9b3d4e1ee1aed291ba9da4394c2c13/src/main/flight/dyn_notch_filter.c)
- [src/main/flight/dyn_notch_filter.h](https://github.com/betaflight/betaflight/blob/bd0a31fe2c9b3d4e1ee1aed291ba9da4394c2c13/src/main/flight/dyn_notch_filter.h)

本类识别 183 条。

## 依赖与许可证

- [LICENSE](https://github.com/betaflight/betaflight/blob/bd0a31fe2c9b3d4e1ee1aed291ba9da4394c2c13/LICENSE)
- [Makefile](https://github.com/betaflight/betaflight/blob/bd0a31fe2c9b3d4e1ee1aed291ba9da4394c2c13/Makefile)
- [README.md](https://github.com/betaflight/betaflight/blob/bd0a31fe2c9b3d4e1ee1aed291ba9da4394c2c13/README.md)

本类识别 3 条。

## 官方示例线索

- [lib/main/BoschSensortec/BMI270-Sensor-API/examples/bmi270/accel/accel.c](https://github.com/betaflight/betaflight/blob/bd0a31fe2c9b3d4e1ee1aed291ba9da4394c2c13/lib/main/BoschSensortec/BMI270-Sensor-API/examples/bmi270/accel/accel.c)
- [lib/main/BoschSensortec/BMI270-Sensor-API/examples/bmi270/accel_gyro/accel_gyro.c](https://github.com/betaflight/betaflight/blob/bd0a31fe2c9b3d4e1ee1aed291ba9da4394c2c13/lib/main/BoschSensortec/BMI270-Sensor-API/examples/bmi270/accel_gyro/accel_gyro.c)
- [lib/main/BoschSensortec/BMI270-Sensor-API/examples/bmi270/any_motion_interrupt/any_motion_interrupt.c](https://github.com/betaflight/betaflight/blob/bd0a31fe2c9b3d4e1ee1aed291ba9da4394c2c13/lib/main/BoschSensortec/BMI270-Sensor-API/examples/bmi270/any_motion_interrupt/any_motion_interrupt.c)
- [lib/main/BoschSensortec/BMI270-Sensor-API/examples/bmi270/common/common.c](https://github.com/betaflight/betaflight/blob/bd0a31fe2c9b3d4e1ee1aed291ba9da4394c2c13/lib/main/BoschSensortec/BMI270-Sensor-API/examples/bmi270/common/common.c)
- [lib/main/BoschSensortec/BMI270-Sensor-API/examples/bmi270/common/common.h](https://github.com/betaflight/betaflight/blob/bd0a31fe2c9b3d4e1ee1aed291ba9da4394c2c13/lib/main/BoschSensortec/BMI270-Sensor-API/examples/bmi270/common/common.h)
- [lib/main/BoschSensortec/BMI270-Sensor-API/examples/bmi270/component_retrim/component_retrim.c](https://github.com/betaflight/betaflight/blob/bd0a31fe2c9b3d4e1ee1aed291ba9da4394c2c13/lib/main/BoschSensortec/BMI270-Sensor-API/examples/bmi270/component_retrim/component_retrim.c)
- [lib/main/BoschSensortec/BMI270-Sensor-API/examples/bmi270/fifo_full_header_mode/fifo_full_header_mode.c](https://github.com/betaflight/betaflight/blob/bd0a31fe2c9b3d4e1ee1aed291ba9da4394c2c13/lib/main/BoschSensortec/BMI270-Sensor-API/examples/bmi270/fifo_full_header_mode/fifo_full_header_mode.c)
- [lib/main/BoschSensortec/BMI270-Sensor-API/examples/bmi270/fifo_full_headerless_mode/fifo_full_headerless_mode.c](https://github.com/betaflight/betaflight/blob/bd0a31fe2c9b3d4e1ee1aed291ba9da4394c2c13/lib/main/BoschSensortec/BMI270-Sensor-API/examples/bmi270/fifo_full_headerless_mode/fifo_full_headerless_mode.c)
- [lib/main/BoschSensortec/BMI270-Sensor-API/examples/bmi270/fifo_watermark_header_mode/fifo_watermark_header_mode.c](https://github.com/betaflight/betaflight/blob/bd0a31fe2c9b3d4e1ee1aed291ba9da4394c2c13/lib/main/BoschSensortec/BMI270-Sensor-API/examples/bmi270/fifo_watermark_header_mode/fifo_watermark_header_mode.c)
- [lib/main/BoschSensortec/BMI270-Sensor-API/examples/bmi270/fifo_watermark_headerless_mode/fifo_watermark_headerless_mode.c](https://github.com/betaflight/betaflight/blob/bd0a31fe2c9b3d4e1ee1aed291ba9da4394c2c13/lib/main/BoschSensortec/BMI270-Sensor-API/examples/bmi270/fifo_watermark_headerless_mode/fifo_watermark_headerless_mode.c)
- [lib/main/BoschSensortec/BMI270-Sensor-API/examples/bmi270/gyro/gyro.c](https://github.com/betaflight/betaflight/blob/bd0a31fe2c9b3d4e1ee1aed291ba9da4394c2c13/lib/main/BoschSensortec/BMI270-Sensor-API/examples/bmi270/gyro/gyro.c)
- [lib/main/BoschSensortec/BMI270-Sensor-API/examples/bmi270/no_motion_interrupt/no_motion_interrupt.c](https://github.com/betaflight/betaflight/blob/bd0a31fe2c9b3d4e1ee1aed291ba9da4394c2c13/lib/main/BoschSensortec/BMI270-Sensor-API/examples/bmi270/no_motion_interrupt/no_motion_interrupt.c)

本类识别 70 条。

## 测试与持续集成线索

- [.github/workflows/auto-close.yml](https://github.com/betaflight/betaflight/blob/bd0a31fe2c9b3d4e1ee1aed291ba9da4394c2c13/.github/workflows/auto-close.yml)
- [.github/workflows/build-release.yml](https://github.com/betaflight/betaflight/blob/bd0a31fe2c9b3d4e1ee1aed291ba9da4394c2c13/.github/workflows/build-release.yml)
- [.github/workflows/ci-sdk.yml](https://github.com/betaflight/betaflight/blob/bd0a31fe2c9b3d4e1ee1aed291ba9da4394c2c13/.github/workflows/ci-sdk.yml)
- [.github/workflows/ci.yml](https://github.com/betaflight/betaflight/blob/bd0a31fe2c9b3d4e1ee1aed291ba9da4394c2c13/.github/workflows/ci.yml)
- [.github/workflows/no-response.yml](https://github.com/betaflight/betaflight/blob/bd0a31fe2c9b3d4e1ee1aed291ba9da4394c2c13/.github/workflows/no-response.yml)
- [.github/workflows/pr-cloud-comment.yml](https://github.com/betaflight/betaflight/blob/bd0a31fe2c9b3d4e1ee1aed291ba9da4394c2c13/.github/workflows/pr-cloud-comment.yml)
- [.github/workflows/pr.yml](https://github.com/betaflight/betaflight/blob/bd0a31fe2c9b3d4e1ee1aed291ba9da4394c2c13/.github/workflows/pr.yml)
- [.github/workflows/push.yml](https://github.com/betaflight/betaflight/blob/bd0a31fe2c9b3d4e1ee1aed291ba9da4394c2c13/.github/workflows/push.yml)
- [.github/workflows/stale.yaml](https://github.com/betaflight/betaflight/blob/bd0a31fe2c9b3d4e1ee1aed291ba9da4394c2c13/.github/workflows/stale.yaml)
- [src/test/ch32h415/pfic_test.c](https://github.com/betaflight/betaflight/blob/bd0a31fe2c9b3d4e1ee1aed291ba9da4394c2c13/src/test/ch32h415/pfic_test.c)
- [src/test/ch32h415/regression.py](https://github.com/betaflight/betaflight/blob/bd0a31fe2c9b3d4e1ee1aed291ba9da4394c2c13/src/test/ch32h415/regression.py)
- [src/test/sitl/sitl_harness.py](https://github.com/betaflight/betaflight/blob/bd0a31fe2c9b3d4e1ee1aed291ba9da4394c2c13/src/test/sitl/sitl_harness.py)

本类识别 221 条。
