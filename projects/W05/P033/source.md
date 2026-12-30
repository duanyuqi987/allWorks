# P033 OpenCV 源码学习记录

上游版本 4.12.0，提交 49486f61fb25722cbcf586b7f4320921d46fb38e。选取仓库自带棋盘标定案例，源码许可证为 Apache-2.0。

1. 样例在样本中检测 9×6 个棋盘内角点，通过 cornerSubPix 把整数邻域内的估计细化为浮点像素，再将有效图像和模型角点配对。棋盘模型全部位于 Z=0 平面，默认格距为 10 个板面长度单位。必须实测格距才能为外参平移赋予真实物理单位。[角点和标定调用](https://github.com/opencv/opencv/blob/49486f61fb25722cbcf586b7f4320921d46fb38e/samples/python/calibrate.py#L113) · [板面坐标构造](https://github.com/opencv/opencv/blob/49486f61fb25722cbcf586b7f4320921d46fb38e/samples/python/calibrate.py#L65)
2. Python 的 findChessboardCorners 接到 calib3d 的 C++ 入口，先检查输入深度、通道数和图案尺寸，随后从候选棋盘四边形恢复规则角点排列。任一帧无法检测时，该帧从标定输入剔除。[角点入口](https://github.com/opencv/opencv/blob/49486f61fb25722cbcf586b7f4320921d46fb38e/modules/calib3d/src/calibinit.cpp#L647)
3. calibrateCamera → calibrateCameraRO → calibrateCameraInternal 联合估计相机内参、畸变和每帧板面到相机的位姿。计算目标为所有有效二维角点的重投影残差。无有效帧时 calibrateCameraRO 校验 nimages > 0；使用错误列数时确实触发了该分支。[入口](https://github.com/opencv/opencv/blob/49486f61fb25722cbcf586b7f4320921d46fb38e/modules/calib3d/src/calibration.cpp#L1306) · [空输入断言](https://github.com/opencv/opencv/blob/49486f61fb25722cbcf586b7f4320921d46fb38e/modules/calib3d/src/calibration.cpp#L1378) · [求解器](https://github.com/opencv/opencv/blob/49486f61fb25722cbcf586b7f4320921d46fb38e/modules/calib3d/src/calibration.cpp#L166)
4. test_projectPoints 比较空畸变数组和 None 时输出及雅可比维度，另外两项测试覆盖单位仿射与 JPEG 编码。本课断言补充实图像上的有效帧、焦距、RMS、去畸变产物和缺少输入错误。[上游测试](https://github.com/opencv/opencv/blob/49486f61fb25722cbcf586b7f4320921d46fb38e/modules/python/test/test_legacy.py#L18)

本例输出的 RMS 针对参加拟合的图像。用独立视角复测之前，工位三维误差与相机外参稳定性仍待验证。
