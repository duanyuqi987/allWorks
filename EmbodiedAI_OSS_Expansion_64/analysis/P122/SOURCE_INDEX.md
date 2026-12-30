# P122 odriverobotics/ODrive 上游源码入口

固定提交 `3a2e4dd1bfbda9e4c534d5c7d8428a99c361e783`，本次读取了 160 个实际检出文件。
Python 解析通过 16 个，失败 0 个。使用 Python 3.12.13。
本节是静态检查。执行官方案例、构建扩展和运行上游测试均以对应阶段的实测为准。

## 构建与环境清单

- [Firmware/Board/v3/Makefile](https://github.com/odriverobotics/ODrive/blob/3a2e4dd1bfbda9e4c534d5c7d8428a99c361e783/Firmware/Board/v3/Makefile)
- [Firmware/Makefile](https://github.com/odriverobotics/ODrive/blob/3a2e4dd1bfbda9e4c534d5c7d8428a99c361e783/Firmware/Makefile)
- [Firmware/fibre-cpp/Makefile](https://github.com/odriverobotics/ODrive/blob/3a2e4dd1bfbda9e4c534d5c7d8428a99c361e783/Firmware/fibre-cpp/Makefile)
- [GUI/package.json](https://github.com/odriverobotics/ODrive/blob/3a2e4dd1bfbda9e4c534d5c7d8428a99c361e783/GUI/package.json)
- [docs/Makefile](https://github.com/odriverobotics/ODrive/blob/3a2e4dd1bfbda9e4c534d5c7d8428a99c361e783/docs/Makefile)
- [tools/requirements.txt](https://github.com/odriverobotics/ODrive/blob/3a2e4dd1bfbda9e4c534d5c7d8428a99c361e783/tools/requirements.txt)
- [tools/setup.py](https://github.com/odriverobotics/ODrive/blob/3a2e4dd1bfbda9e4c534d5c7d8428a99c361e783/tools/setup.py)

## 上游样例候选

当前检出范围内未发现。

## 上游测试候选

- [Firmware/Tests/test_can.cpp](https://github.com/odriverobotics/ODrive/blob/3a2e4dd1bfbda9e4c534d5c7d8428a99c361e783/Firmware/Tests/test_can.cpp)
- [Firmware/Tests/test_rotate.cpp](https://github.com/odriverobotics/ODrive/blob/3a2e4dd1bfbda9e4c534d5c7d8428a99c361e783/Firmware/Tests/test_rotate.cpp)
- [Firmware/Tests/test_runner.cpp](https://github.com/odriverobotics/ODrive/blob/3a2e4dd1bfbda9e4c534d5c7d8428a99c361e783/Firmware/Tests/test_runner.cpp)
- [Firmware/Tests/test_timer.cpp](https://github.com/odriverobotics/ODrive/blob/3a2e4dd1bfbda9e4c534d5c7d8428a99c361e783/Firmware/Tests/test_timer.cpp)
- [Firmware/Tests/test_trap_traj.cpp](https://github.com/odriverobotics/ODrive/blob/3a2e4dd1bfbda9e4c534d5c7d8428a99c361e783/Firmware/Tests/test_trap_traj.cpp)

## 主要 Python 文件与入口符号

- [Firmware/sampler.py](https://github.com/odriverobotics/ODrive/blob/3a2e4dd1bfbda9e4c534d5c7d8428a99c361e783/Firmware/sampler.py) · `OpenOCDCMSampler`
- [tools/run_tests.py](https://github.com/odriverobotics/ODrive/blob/3a2e4dd1bfbda9e4c534d5c7d8428a99c361e783/tools/run_tests.py) · `for_all_parallel`
- [tools/setup_hall_as_index.py](https://github.com/odriverobotics/ODrive/blob/3a2e4dd1bfbda9e4c534d5c7d8428a99c361e783/tools/setup_hall_as_index.py) · `wait_and_exit_on_error`
- [docs/exts/fibre_autodoc.py](https://github.com/odriverobotics/ODrive/blob/3a2e4dd1bfbda9e4c534d5c7d8428a99c361e783/docs/exts/fibre_autodoc.py) · `load_file`、`add_indent`、`format_docstring`、`Documenter`、`MethodDocumenter`、`AttributeDocumenter`
