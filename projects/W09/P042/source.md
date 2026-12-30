# P042 FoundationPose 源码学习记录

源码锁定在 `a1b694b83e633c2cb6115b9063d940a687759392`。

1. 官方脚本在第一帧读取 RGB-D、内参和实例掩膜并调用 register，之后调用 track_one。每帧对象到相机的变换保存成 4×4 矩阵。 [run_demo.py:44](https://github.com/NVlabs/FoundationPose/blob/a1b694b83e633c2cb6115b9063d940a687759392/run_demo.py#L44)
2. 读取器将原始深度除以 1000 转成米，最近邻缩放保持深度边界。低于 1 mm 或超出最大距离的像素置零。 [datareader.py:122](https://github.com/NVlabs/FoundationPose/blob/a1b694b83e633c2cb6115b9063d940a687759392/datareader.py#L122)
3. 注册先腐蚀和平滑深度，检查掩膜内有效点数，再构造旋转候选及共享平移，用渲染驱动的网络细化和打分。有效点少于四时提前返回平移估计。 [estimater.py:159](https://github.com/NVlabs/FoundationPose/blob/a1b694b83e633c2cb6115b9063d940a687759392/estimater.py#L159)

4. 评分网络给注册候选排序，细化网络也用于以后每帧的单姿态更新。`pose_last` 保存的是以网格中心为原点的中间姿态，写盘前组合平移恢复原始对象坐标。输出 `ob_in_cam` 是对象坐标到 OpenCV 相机坐标的齐次变换，平移单位为米。 [estimater.py:204](https://github.com/NVlabs/FoundationPose/blob/a1b694b83e633c2cb6115b9063d940a687759392/estimater.py#L204)

合成输入实测中，空掩膜触发提前返回，返回单位矩阵并保持 `pose_last` 为空，随后的首个跟踪调用抛出 `RuntimeError`。消费方应结合初始化状态解读矩阵。相机内参反投影、原生候选聚类和 Warp 深度腐蚀的断言见 [课程脚本](check-contracts.py)。

固定提交提供了 `check_env.py --demo-data` 安装自检。该脚本对缺少权重或样例只输出警告，独立回归测试套件不适用。本课程以实际权重推理和外部断言记录运行结果。 [check_env.py](https://github.com/NVlabs/FoundationPose/blob/a1b694b83e633c2cb6115b9063d940a687759392/check_env.py)
