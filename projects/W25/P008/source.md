# P008 EdgeTX 源码分析

源码固定在 `587ed375ee973de7762e27d95d9a28c72f8e4060`。沿 SDL 模拟器从桌面参数进入无线电控制模型。

1. `CMakePresets.json` 定义主机目标。SDL 程序从 `main` 处理显示、虚拟控制件和本地参数，随后调用 `simuInit`、`simuStart` 启动共用的无线电核心。 [主机构建预设](https://github.com/EdgeTX/edgetx/blob/587ed375ee973de7762e27d95d9a28c72f8e4060/CMakePresets.json#L43) [SDL 入口](https://github.com/EdgeTX/edgetx/blob/587ed375ee973de7762e27d95d9a28c72f8e4060/radio/src/targets/simu/sdl_simu.cpp#L685) [无线电核心启动](https://github.com/EdgeTX/edgetx/blob/587ed375ee973de7762e27d95d9a28c72f8e4060/radio/src/targets/simu/sdl_simu.cpp#L787)
2. SDL 启动参数由独立参数解析器处理，宽高先被转换并校验，再用于初始化窗口。主机单测直接对无线电模型求值，例如通用变量限幅和飞行模式下的行为。 [参数解析](https://github.com/EdgeTX/edgetx/blob/587ed375ee973de7762e27d95d9a28c72f8e4060/radio/src/targets/simu/arg_parser.cpp#L19) [混控断言](https://github.com/EdgeTX/edgetx/blob/587ed375ee973de7762e27d95d9a28c72f8e4060/radio/src/tests/mixer.cpp#L824)
