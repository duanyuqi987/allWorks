# P042 FoundationPose 源码学习记录

源码锁定在 `a1b694b83e633c2cb6115b9063d940a687759392`。

1. 官方脚本在第一帧读取 RGB-D、内参和实例掩膜并调用 register，之后调用 track_one。每帧对象到相机的变换保存成 4×4 矩阵。 [run_demo.py:44](https://github.com/NVlabs/FoundationPose/blob/a1b694b83e633c2cb6115b9063d940a687759392/run_demo.py#L44)
2. 读取器将原始深度除以 1000 转成米，最近邻缩放保持深度边界。低于 1 mm 或超出最大距离的像素置零。 [datareader.py:122](https://github.com/NVlabs/FoundationPose/blob/a1b694b83e633c2cb6115b9063d940a687759392/datareader.py#L122)
3. 注册先腐蚀和平滑深度，检查掩膜内有效点数，再构造旋转候选及共享平移，用渲染驱动的网络细化和打分。有效点少于四时提前返回平移估计。 [estimater.py:159](https://github.com/NVlabs/FoundationPose/blob/a1b694b83e633c2cb6115b9063d940a687759392/estimater.py#L159)

待查验对照是官方跟踪帧的矩阵与退化掩膜的提前返回。官方渲染上下文和深度变换需要 CUDA。
