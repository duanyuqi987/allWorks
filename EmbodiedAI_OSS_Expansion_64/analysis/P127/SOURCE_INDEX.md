# P127 mit-biomimetics/Cheetah-Software 上游源码入口

固定提交 `c71c5a138d3e418cc833e94e25357ceea8955daa`，本次读取了 984 个实际检出文件。
Python 解析通过 32 个，失败 0 个。使用 Python 3.12.13。
本节是静态检查。执行官方案例、构建扩展和运行上游测试均以对应阶段的实测为准。

## 构建与环境清单

- [CMakeLists.txt](https://github.com/mit-biomimetics/Cheetah-Software/blob/c71c5a138d3e418cc833e94e25357ceea8955daa/CMakeLists.txt)
- [common/CMakeLists.txt](https://github.com/mit-biomimetics/Cheetah-Software/blob/c71c5a138d3e418cc833e94e25357ceea8955daa/common/CMakeLists.txt)
- [common/FootstepPlanner/CMakeLists.txt](https://github.com/mit-biomimetics/Cheetah-Software/blob/c71c5a138d3e418cc833e94e25357ceea8955daa/common/FootstepPlanner/CMakeLists.txt)
- [rc_test/CMakeLists.txt](https://github.com/mit-biomimetics/Cheetah-Software/blob/c71c5a138d3e418cc833e94e25357ceea8955daa/rc_test/CMakeLists.txt)
- [robot/CMakeLists.txt](https://github.com/mit-biomimetics/Cheetah-Software/blob/c71c5a138d3e418cc833e94e25357ceea8955daa/robot/CMakeLists.txt)
- [scripts/lcm-log2smat/CMakeLists.txt](https://github.com/mit-biomimetics/Cheetah-Software/blob/c71c5a138d3e418cc833e94e25357ceea8955daa/scripts/lcm-log2smat/CMakeLists.txt)
- [scripts/lcm-log2smat/Makefile](https://github.com/mit-biomimetics/Cheetah-Software/blob/c71c5a138d3e418cc833e94e25357ceea8955daa/scripts/lcm-log2smat/Makefile)
- [sim/CMakeLists.txt](https://github.com/mit-biomimetics/Cheetah-Software/blob/c71c5a138d3e418cc833e94e25357ceea8955daa/sim/CMakeLists.txt)
- [third-party/CMakeLists.txt](https://github.com/mit-biomimetics/Cheetah-Software/blob/c71c5a138d3e418cc833e94e25357ceea8955daa/third-party/CMakeLists.txt)
- [third-party/Goldfarb_Optimizer/CMakeLists.txt](https://github.com/mit-biomimetics/Cheetah-Software/blob/c71c5a138d3e418cc833e94e25357ceea8955daa/third-party/Goldfarb_Optimizer/CMakeLists.txt)
- [third-party/JCQP/CMakeLists.txt](https://github.com/mit-biomimetics/Cheetah-Software/blob/c71c5a138d3e418cc833e94e25357ceea8955daa/third-party/JCQP/CMakeLists.txt)
- [third-party/ParamHandler/CMakeLists.txt](https://github.com/mit-biomimetics/Cheetah-Software/blob/c71c5a138d3e418cc833e94e25357ceea8955daa/third-party/ParamHandler/CMakeLists.txt)
- [third-party/SOEM/CMakeLists.txt](https://github.com/mit-biomimetics/Cheetah-Software/blob/c71c5a138d3e418cc833e94e25357ceea8955daa/third-party/SOEM/CMakeLists.txt)
- [third-party/inih/CMakeLists.txt](https://github.com/mit-biomimetics/Cheetah-Software/blob/c71c5a138d3e418cc833e94e25357ceea8955daa/third-party/inih/CMakeLists.txt)

## 上游样例候选

- [third-party/osqp/examples/osqp_demo.c](https://github.com/mit-biomimetics/Cheetah-Software/blob/c71c5a138d3e418cc833e94e25357ceea8955daa/third-party/osqp/examples/osqp_demo.c)
- [third-party/osqp/lin_sys/direct/qdldl/qdldl_sources/examples/c/example.c](https://github.com/mit-biomimetics/Cheetah-Software/blob/c71c5a138d3e418cc833e94e25357ceea8955daa/third-party/osqp/lin_sys/direct/qdldl/qdldl_sources/examples/c/example.c)

## 上游测试候选

- [common/test/python_plot/plot_curve.py](https://github.com/mit-biomimetics/Cheetah-Software/blob/c71c5a138d3e418cc833e94e25357ceea8955daa/common/test/python_plot/plot_curve.py)
- [common/test/python_plot/plot_spline.py](https://github.com/mit-biomimetics/Cheetah-Software/blob/c71c5a138d3e418cc833e94e25357ceea8955daa/common/test/python_plot/plot_spline.py)
- [common/test/python_plot/plot_spline_1d.py](https://github.com/mit-biomimetics/Cheetah-Software/blob/c71c5a138d3e418cc833e94e25357ceea8955daa/common/test/python_plot/plot_spline_1d.py)
- [common/test/python_plot/plot_spline_opt.py](https://github.com/mit-biomimetics/Cheetah-Software/blob/c71c5a138d3e418cc833e94e25357ceea8955daa/common/test/python_plot/plot_spline_opt.py)
- [common/test/test_ControlParameters.cpp](https://github.com/mit-biomimetics/Cheetah-Software/blob/c71c5a138d3e418cc833e94e25357ceea8955daa/common/test/test_ControlParameters.cpp)
- [common/test/test_ImuSimulator.cpp](https://github.com/mit-biomimetics/Cheetah-Software/blob/c71c5a138d3e418cc833e94e25357ceea8955daa/common/test/test_ImuSimulator.cpp)
- [common/test/test_JCQP.cpp](https://github.com/mit-biomimetics/Cheetah-Software/blob/c71c5a138d3e418cc833e94e25357ceea8955daa/common/test/test_JCQP.cpp)
- [common/test/test_LegController.cpp](https://github.com/mit-biomimetics/Cheetah-Software/blob/c71c5a138d3e418cc833e94e25357ceea8955daa/common/test/test_LegController.cpp)
- [common/test/test_actuatorModel.cpp](https://github.com/mit-biomimetics/Cheetah-Software/blob/c71c5a138d3e418cc833e94e25357ceea8955daa/common/test/test_actuatorModel.cpp)
- [common/test/test_casadi.cpp](https://github.com/mit-biomimetics/Cheetah-Software/blob/c71c5a138d3e418cc833e94e25357ceea8955daa/common/test/test_casadi.cpp)
- [common/test/test_cheetah3_model.cpp](https://github.com/mit-biomimetics/Cheetah-Software/blob/c71c5a138d3e418cc833e94e25357ceea8955daa/common/test/test_cheetah3_model.cpp)
- [common/test/test_dynamics.cpp](https://github.com/mit-biomimetics/Cheetah-Software/blob/c71c5a138d3e418cc833e94e25357ceea8955daa/common/test/test_dynamics.cpp)

## 主要 Python 文件与入口符号

- [scripts/network_config.py](https://github.com/mit-biomimetics/Cheetah-Software/blob/c71c5a138d3e418cc833e94e25357ceea8955daa/scripts/network_config.py) · `get_saved_interface_name`、`get_likely_iface`、`main`
- [scripts/lcm-log2smat/python/lcmlog2smat/log_to_smat.py](https://github.com/mit-biomimetics/Cheetah-Software/blob/c71c5a138d3e418cc833e94e25357ceea8955daa/scripts/lcm-log2smat/python/lcmlog2smat/log_to_smat.py) · `usage`、`msg_getfields`、`msg_getconstants`、`msg_to_dict`、`deleteStatusMsg`、`parse_and_save`
- [scripts/lcm-log2smat/python/lcmlog2smat/scan_for_lcmtypes.py](https://github.com/mit-biomimetics/Cheetah-Software/blob/c71c5a138d3e418cc833e94e25357ceea8955daa/scripts/lcm-log2smat/python/lcmlog2smat/scan_for_lcmtypes.py) · `find_lcmtypes`、`make_lcmtype_dictionary`
