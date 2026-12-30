# P121 mjbots/moteus 上游源码入口

固定提交 `06f54b5c590864261701f5b462dbfbc92b31826e`，本次读取了 160 个实际检出文件。
Python 解析通过 57 个，失败 0 个。使用 Python 3.12.13。
本节是静态检查。执行官方案例、构建扩展和运行上游测试均以对应阶段的实测为准。

## 构建与环境清单

- [CMakeLists.txt](https://github.com/mjbots/moteus/blob/06f54b5c590864261701f5b462dbfbc92b31826e/CMakeLists.txt)
- [fw/emulator/zmu_cortex_m/Cargo.toml](https://github.com/mjbots/moteus/blob/06f54b5c590864261701f5b462dbfbc92b31826e/fw/emulator/zmu_cortex_m/Cargo.toml)
- [lib/rust/Cargo.toml](https://github.com/mjbots/moteus/blob/06f54b5c590864261701f5b462dbfbc92b31826e/lib/rust/Cargo.toml)
- [lib/rust/moteus-derive/Cargo.toml](https://github.com/mjbots/moteus/blob/06f54b5c590864261701f5b462dbfbc92b31826e/lib/rust/moteus-derive/Cargo.toml)
- [lib/rust/moteus-protocol/Cargo.toml](https://github.com/mjbots/moteus/blob/06f54b5c590864261701f5b462dbfbc92b31826e/lib/rust/moteus-protocol/Cargo.toml)
- [lib/rust/moteus/Cargo.toml](https://github.com/mjbots/moteus/blob/06f54b5c590864261701f5b462dbfbc92b31826e/lib/rust/moteus/Cargo.toml)

## 上游样例候选

- [lib/cpp/examples/bandwidth_test.cc](https://github.com/mjbots/moteus/blob/06f54b5c590864261701f5b462dbfbc92b31826e/lib/cpp/examples/bandwidth_test.cc)
- [lib/cpp/examples/diagnostic_protocol.cc](https://github.com/mjbots/moteus/blob/06f54b5c590864261701f5b462dbfbc92b31826e/lib/cpp/examples/diagnostic_protocol.cc)
- [lib/cpp/examples/multiple_cycle.cc](https://github.com/mjbots/moteus/blob/06f54b5c590864261701f5b462dbfbc92b31826e/lib/cpp/examples/multiple_cycle.cc)
- [lib/cpp/examples/nlateral_teleop.cc](https://github.com/mjbots/moteus/blob/06f54b5c590864261701f5b462dbfbc92b31826e/lib/cpp/examples/nlateral_teleop.cc)
- [lib/cpp/examples/simple.cc](https://github.com/mjbots/moteus/blob/06f54b5c590864261701f5b462dbfbc92b31826e/lib/cpp/examples/simple.cc)
- [lib/cpp/examples/simple_teleop.cc](https://github.com/mjbots/moteus/blob/06f54b5c590864261701f5b462dbfbc92b31826e/lib/cpp/examples/simple_teleop.cc)
- [lib/cpp/examples/timeout_debug.cc](https://github.com/mjbots/moteus/blob/06f54b5c590864261701f5b462dbfbc92b31826e/lib/cpp/examples/timeout_debug.cc)
- [lib/cpp/examples/wait_complete.cc](https://github.com/mjbots/moteus/blob/06f54b5c590864261701f5b462dbfbc92b31826e/lib/cpp/examples/wait_complete.cc)
- [lib/python/examples/bandwidth_test.py](https://github.com/mjbots/moteus/blob/06f54b5c590864261701f5b462dbfbc92b31826e/lib/python/examples/bandwidth_test.py)
- [lib/python/examples/csv_output.py](https://github.com/mjbots/moteus/blob/06f54b5c590864261701f5b462dbfbc92b31826e/lib/python/examples/csv_output.py)
- [lib/python/examples/diagnostic_protocol.py](https://github.com/mjbots/moteus/blob/06f54b5c590864261701f5b462dbfbc92b31826e/lib/python/examples/diagnostic_protocol.py)
- [lib/python/examples/gpio.py](https://github.com/mjbots/moteus/blob/06f54b5c590864261701f5b462dbfbc92b31826e/lib/python/examples/gpio.py)

## 上游测试候选

- [lib/python/moteus/test/aiostream_test.py](https://github.com/mjbots/moteus/blob/06f54b5c590864261701f5b462dbfbc92b31826e/lib/python/moteus/test/aiostream_test.py)
- [lib/python/moteus/test/async_timeout_test.py](https://github.com/mjbots/moteus/blob/06f54b5c590864261701f5b462dbfbc92b31826e/lib/python/moteus/test/async_timeout_test.py)
- [lib/python/moteus/test/calibrate_encoder_test.py](https://github.com/mjbots/moteus/blob/06f54b5c590864261701f5b462dbfbc92b31826e/lib/python/moteus/test/calibrate_encoder_test.py)
- [lib/python/moteus/test/discovery_test.py](https://github.com/mjbots/moteus/blob/06f54b5c590864261701f5b462dbfbc92b31826e/lib/python/moteus/test/discovery_test.py)
- [lib/python/moteus/test/fdcanusb_test.py](https://github.com/mjbots/moteus/blob/06f54b5c590864261701f5b462dbfbc92b31826e/lib/python/moteus/test/fdcanusb_test.py)
- [lib/python/moteus/test/fdcanusb_test_base.py](https://github.com/mjbots/moteus/blob/06f54b5c590864261701f5b462dbfbc92b31826e/lib/python/moteus/test/fdcanusb_test_base.py)
- [lib/python/moteus/test/ld_saturation_test.py](https://github.com/mjbots/moteus/blob/06f54b5c590864261701f5b462dbfbc92b31826e/lib/python/moteus/test/ld_saturation_test.py)
- [lib/python/moteus/test/mock_serial.py](https://github.com/mjbots/moteus/blob/06f54b5c590864261701f5b462dbfbc92b31826e/lib/python/moteus/test/mock_serial.py)
- [lib/python/moteus/test/moteus_test.py](https://github.com/mjbots/moteus/blob/06f54b5c590864261701f5b462dbfbc92b31826e/lib/python/moteus/test/moteus_test.py)
- [lib/python/moteus/test/moteus_tool_test.py](https://github.com/mjbots/moteus/blob/06f54b5c590864261701f5b462dbfbc92b31826e/lib/python/moteus/test/moteus_tool_test.py)
- [lib/python/moteus/test/multiplex_test.py](https://github.com/mjbots/moteus/blob/06f54b5c590864261701f5b462dbfbc92b31826e/lib/python/moteus/test/multiplex_test.py)
- [lib/python/moteus/test/protocol_test.py](https://github.com/mjbots/moteus/blob/06f54b5c590864261701f5b462dbfbc92b31826e/lib/python/moteus/test/protocol_test.py)

## 主要 Python 文件与入口符号

- [docs/main.py](https://github.com/mjbots/moteus/blob/06f54b5c590864261701f5b462dbfbc92b31826e/docs/main.py) · `define_env`
- [lib/python/moteus/aiostream.py](https://github.com/mjbots/moteus/blob/06f54b5c590864261701f5b462dbfbc92b31826e/lib/python/moteus/aiostream.py) · `_async_set_future`、`_async_set_future_exc`、`_run_queue`、`AioStream`
- [lib/python/moteus/async_timeout.py](https://github.com/mjbots/moteus/blob/06f54b5c590864261701f5b462dbfbc92b31826e/lib/python/moteus/async_timeout.py) · `Timeout`、`timeout`
- [lib/python/moteus/calibrate_encoder.py](https://github.com/mjbots/moteus/blob/06f54b5c590864261701f5b462dbfbc92b31826e/lib/python/moteus/calibrate_encoder.py) · `Entry`、`File`、`_parse_entry`、`check_line`、`parse_file`、`_wrap_uint16`
- [lib/python/moteus/command.py](https://github.com/mjbots/moteus/blob/06f54b5c590864261701f5b462dbfbc92b31826e/lib/python/moteus/command.py) · `Command`
- [lib/python/moteus/device_info.py](https://github.com/mjbots/moteus/blob/06f54b5c590864261701f5b462dbfbc92b31826e/lib/python/moteus/device_info.py) · `DeviceAddress`、`DeviceInfo`
- [lib/python/moteus/fdcanusb.py](https://github.com/mjbots/moteus/blob/06f54b5c590864261701f5b462dbfbc92b31826e/lib/python/moteus/fdcanusb.py) · `Fdcanusb`
- [lib/python/moteus/fdcanusb_device.py](https://github.com/mjbots/moteus/blob/06f54b5c590864261701f5b462dbfbc92b31826e/lib/python/moteus/fdcanusb_device.py) · `_hexify`、`_compute_crc8`、`_append_checksum`、`_strip_and_validate_checksum`、`_dehexify`、`_get_fdcanusb_properties`
- [lib/python/moteus/ld_measure.py](https://github.com/mjbots/moteus/blob/06f54b5c590864261701f5b462dbfbc92b31826e/lib/python/moteus/ld_measure.py) · `LdSweepParams`、`LdSweepPlan`、`compute_sweep_plan`、`_speed_and_omega`、`_pi_update`、`_ld_startup`
- [lib/python/moteus/ld_saturation.py](https://github.com/mjbots/moteus/blob/06f54b5c590864261701f5b462dbfbc92b31826e/lib/python/moteus/ld_saturation.py) · `LdFitDetails`、`median`、`per_level_regression`、`reject_outliers`、`global_fit`、`analyze_detailed`
- [lib/python/moteus/manual_calibrate_encoder.py](https://github.com/mjbots/moteus/blob/06f54b5c590864261701f5b462dbfbc92b31826e/lib/python/moteus/manual_calibrate_encoder.py) · `main`
- [lib/python/moteus/moteus.py](https://github.com/mjbots/moteus/blob/06f54b5c590864261701f5b462dbfbc92b31826e/lib/python/moteus/moteus.py) · `namedtuple_to_dict`、`_merge_resolutions`、`QueryResolution`、`PositionResolution`、`VFOCResolution`、`CurrentResolution`
