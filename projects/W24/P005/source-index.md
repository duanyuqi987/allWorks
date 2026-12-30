# P005 上游源码索引

课程周次 W24。真实提交为 b8654829626bff67e492cd948ae27aa0303d5660，Git 树有 1284 条文件或子模块记录。

[固定提交](https://github.com/bitcraze/crazyflie-firmware/tree/b8654829626bff67e492cd948ae27aa0303d5660) · [课程阅读要求](../../../inputs/EmbodiedAI_95_Labs_48Weeks/weeks/W24/P005_crazyflie-firmware/SOURCE_MAP.md)

以下入口来自该提交的文件树。调用链、可运行用例与测试结果见各项目验收记录。

## 课程提及路径

- [src/drivers/Kbuild](https://github.com/bitcraze/crazyflie-firmware/blob/b8654829626bff67e492cd948ae27aa0303d5660/src/drivers/Kbuild)
- [src/platform/Kbuild](https://github.com/bitcraze/crazyflie-firmware/blob/b8654829626bff67e492cd948ae27aa0303d5660/src/platform/Kbuild)
- [src/drivers/interface/adc.h](https://github.com/bitcraze/crazyflie-firmware/blob/b8654829626bff67e492cd948ae27aa0303d5660/src/drivers/interface/adc.h)
- [src/drivers/interface/ak8963.h](https://github.com/bitcraze/crazyflie-firmware/blob/b8654829626bff67e492cd948ae27aa0303d5660/src/drivers/interface/ak8963.h)
- [src/drivers/interface/cppm.h](https://github.com/bitcraze/crazyflie-firmware/blob/b8654829626bff67e492cd948ae27aa0303d5660/src/drivers/interface/cppm.h)
- [src/drivers/interface/eeprom.h](https://github.com/bitcraze/crazyflie-firmware/blob/b8654829626bff67e492cd948ae27aa0303d5660/src/drivers/interface/eeprom.h)
- [src/drivers/interface/exti.h](https://github.com/bitcraze/crazyflie-firmware/blob/b8654829626bff67e492cd948ae27aa0303d5660/src/drivers/interface/exti.h)
- [src/drivers/interface/fatfs_sd.h](https://github.com/bitcraze/crazyflie-firmware/blob/b8654829626bff67e492cd948ae27aa0303d5660/src/drivers/interface/fatfs_sd.h)
- [src/drivers/interface/hmc5883l.h](https://github.com/bitcraze/crazyflie-firmware/blob/b8654829626bff67e492cd948ae27aa0303d5660/src/drivers/interface/hmc5883l.h)
- [src/drivers/interface/i2c_drv.h](https://github.com/bitcraze/crazyflie-firmware/blob/b8654829626bff67e492cd948ae27aa0303d5660/src/drivers/interface/i2c_drv.h)
- [src/drivers/interface/i2cdev.h](https://github.com/bitcraze/crazyflie-firmware/blob/b8654829626bff67e492cd948ae27aa0303d5660/src/drivers/interface/i2cdev.h)
- [src/drivers/interface/led.h](https://github.com/bitcraze/crazyflie-firmware/blob/b8654829626bff67e492cd948ae27aa0303d5660/src/drivers/interface/led.h)

本类识别 224 条。

## 依赖与许可证

- [LICENSE.txt](https://github.com/bitcraze/crazyflie-firmware/blob/b8654829626bff67e492cd948ae27aa0303d5660/LICENSE.txt)
- [Makefile](https://github.com/bitcraze/crazyflie-firmware/blob/b8654829626bff67e492cd948ae27aa0303d5660/Makefile)
- [README.md](https://github.com/bitcraze/crazyflie-firmware/blob/b8654829626bff67e492cd948ae27aa0303d5660/README.md)

本类识别 3 条。

## 官方示例线索

- [examples/app_p2p_DTR/cload-all.sh](https://github.com/bitcraze/crazyflie-firmware/blob/b8654829626bff67e492cd948ae27aa0303d5660/examples/app_p2p_DTR/cload-all.sh)
- [tools/usdlog/example.py](https://github.com/bitcraze/crazyflie-firmware/blob/b8654829626bff67e492cd948ae27aa0303d5660/tools/usdlog/example.py)
- [examples/app_appchannel_test/src/appchannel_test.c](https://github.com/bitcraze/crazyflie-firmware/blob/b8654829626bff67e492cd948ae27aa0303d5660/examples/app_appchannel_test/src/appchannel_test.c)
- [examples/app_appchannel_test/tools/appchannelTest.py](https://github.com/bitcraze/crazyflie-firmware/blob/b8654829626bff67e492cd948ae27aa0303d5660/examples/app_appchannel_test/tools/appchannelTest.py)
- [examples/app_hello_file_tree/src/hello_file_tree.c](https://github.com/bitcraze/crazyflie-firmware/blob/b8654829626bff67e492cd948ae27aa0303d5660/examples/app_hello_file_tree/src/hello_file_tree.c)
- [examples/app_hello_rs/src/lib.rs](https://github.com/bitcraze/crazyflie-firmware/blob/b8654829626bff67e492cd948ae27aa0303d5660/examples/app_hello_rs/src/lib.rs)
- [examples/app_hello_world-cpp/src/hello_world.cpp](https://github.com/bitcraze/crazyflie-firmware/blob/b8654829626bff67e492cd948ae27aa0303d5660/examples/app_hello_world-cpp/src/hello_world.cpp)
- [examples/app_hello_world/src/hello_world.c](https://github.com/bitcraze/crazyflie-firmware/blob/b8654829626bff67e492cd948ae27aa0303d5660/examples/app_hello_world/src/hello_world.c)
- [examples/app_internal_param_log/src/internal_param_log.c](https://github.com/bitcraze/crazyflie-firmware/blob/b8654829626bff67e492cd948ae27aa0303d5660/examples/app_internal_param_log/src/internal_param_log.c)
- [examples/app_out_of_tree_controller/src/out_of_tree_controller.c](https://github.com/bitcraze/crazyflie-firmware/blob/b8654829626bff67e492cd948ae27aa0303d5660/examples/app_out_of_tree_controller/src/out_of_tree_controller.c)
- [examples/app_p2p_DTR/src/p2p_DTR_app.c](https://github.com/bitcraze/crazyflie-firmware/blob/b8654829626bff67e492cd948ae27aa0303d5660/examples/app_p2p_DTR/src/p2p_DTR_app.c)
- [examples/app_peer_to_peer/src/peer_to_peer.c](https://github.com/bitcraze/crazyflie-firmware/blob/b8654829626bff67e492cd948ae27aa0303d5660/examples/app_peer_to_peer/src/peer_to_peer.c)

本类识别 19 条。

## 测试与持续集成线索

- [.github/workflows/CI.yml](https://github.com/bitcraze/crazyflie-firmware/blob/b8654829626bff67e492cd948ae27aa0303d5660/.github/workflows/CI.yml)
- [.github/workflows/release.yml](https://github.com/bitcraze/crazyflie-firmware/blob/b8654829626bff67e492cd948ae27aa0303d5660/.github/workflows/release.yml)
- [test/platform/test_platform.c](https://github.com/bitcraze/crazyflie-firmware/blob/b8654829626bff67e492cd948ae27aa0303d5660/test/platform/test_platform.c)
- [test/platform/test_platform_stm32f4.c](https://github.com/bitcraze/crazyflie-firmware/blob/b8654829626bff67e492cd948ae27aa0303d5660/test/platform/test_platform_stm32f4.c)
- [test/testSupport/cfassert_in_test.c](https://github.com/bitcraze/crazyflie-firmware/blob/b8654829626bff67e492cd948ae27aa0303d5660/test/testSupport/cfassert_in_test.c)
- [test/testSupport/crtp_localization_serviceMocks.c](https://github.com/bitcraze/crazyflie-firmware/blob/b8654829626bff67e492cd948ae27aa0303d5660/test/testSupport/crtp_localization_serviceMocks.c)
- [test/testSupport/crtp_localization_serviceMocks.h](https://github.com/bitcraze/crazyflie-firmware/blob/b8654829626bff67e492cd948ae27aa0303d5660/test/testSupport/crtp_localization_serviceMocks.h)
- [test/testSupport/dw1000Mocks.c](https://github.com/bitcraze/crazyflie-firmware/blob/b8654829626bff67e492cd948ae27aa0303d5660/test/testSupport/dw1000Mocks.c)
- [test/testSupport/dw1000Mocks.h](https://github.com/bitcraze/crazyflie-firmware/blob/b8654829626bff67e492cd948ae27aa0303d5660/test/testSupport/dw1000Mocks.h)
- [test/testSupport/freertosMocks.c](https://github.com/bitcraze/crazyflie-firmware/blob/b8654829626bff67e492cd948ae27aa0303d5660/test/testSupport/freertosMocks.c)
- [test/testSupport/freertosMocks.h](https://github.com/bitcraze/crazyflie-firmware/blob/b8654829626bff67e492cd948ae27aa0303d5660/test/testSupport/freertosMocks.h)
- [test/deck/api/test_deckctrl_gpio.c](https://github.com/bitcraze/crazyflie-firmware/blob/b8654829626bff67e492cd948ae27aa0303d5660/test/deck/api/test_deckctrl_gpio.c)

本类识别 81 条。
