# P043 CoTracker 源码学习记录

提交 82e02e8029753ad4ef13cf06be7f4fc5facdda4d。本例仅进行本地学习，模型卡注明 CC-BY-NC-4.0。[上游许可说明](https://github.com/facebookresearch/co-tracker/blob/82e02e8029753ad4ef13cf06be7f4fc5facdda4d/README.md#license) · [权重条款](https://huggingface.co/facebook/cotracker3)

1. 官方 README 将视频排列为 B×T×3×H×W，使用离线入口一次送入视频子序列。课程使用相同示例录像及对应 scaled_offline 权重，帧图像为原始 RGB 像素。[官方短例](https://github.com/facebookresearch/co-tracker/blob/82e02e8029753ad4ef13cf06be7f4fc5facdda4d/README.md#offline-mode)
2. Predictor 在内部网格尺度上构造 (t,x,y) 查询，按视频分辨率映射像素，调用离线迭代器更新轨迹及可见性。回到原视频尺度前将查询点首帧钉回原始位置，可见性的内部阈值为 0.9。[查询构造与坐标还原](https://github.com/facebookresearch/co-tracker/blob/82e02e8029753ad4ef13cf06be7f4fc5facdda4d/cotracker/predictor.py#L100) · [离线迭代](https://github.com/facebookresearch/co-tracker/blob/82e02e8029753ad4ef13cf06be7f4fc5facdda4d/cotracker/models/core/cotracker/cotracker3_offline.py#L19)
3. 上游双线性采样测试覆盖图像与时间体数据的恒等采样，以及 align_corners 两种取值。课程断言补充图像外零填充及真实模型输出的查询锚点。[上游采样测试](https://github.com/facebookresearch/co-tracker/blob/82e02e8029753ad4ef13cf06be7f4fc5facdda4d/tests/test_bilinear_sample.py#L13)

可见比例是模型输出的统计，遮挡误检率和 ID 指标需要带逐帧真值的视频才能计算。
