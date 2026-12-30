# P105 Bullet3 许可核查

| 范围 | 已核对的边界 |
| --- | --- |
| Bullet 根源码 | `LICENSE.txt` 声明默认采用 zlib，保留版权和说明，修改版本标明来源。根许可列明 `Extras`、`examples/ThirdPartyLibs` 例外，分发时以具体文件标示为准。 [固定许可](https://github.com/bulletphysics/bullet3/blob/d3afe76132fc76b0f9b2359cbaef47a3766e7fbb/LICENSE.txt) |
| PyBullet 二进制发行包 | `3.2.7` 是 PyPI 独立发行版本，依赖锁逐文件校验摘要，核心代码与发行包附带的数据和第三方组件分别核查。 [发行文件](https://pypi.org/project/pybullet/3.2.7/#files) |
| 上游原生测试 | 仓内 GoogleTest 1.7.0 的头文件携带 Google 的三条款式许可。它用于构建碰撞测试，许可与 Bullet 的 zlib 条款分开。 [固定头文件许可](https://github.com/bulletphysics/bullet3/blob/d3afe76132fc76b0f9b2359cbaef47a3766e7fbb/test/gtest-1.7.0/include/gtest/gtest.h#L1) |
| 模型与数据 | 课程输入为程序创建的平面、球体、一个滑动关节及合成初值。官方 Jacobian 例子使用随包的 `TwoJointRobot_w_fixedJoints.urdf` 和 `plane.urdf`，仅在项目运行环境读取。 [课程输入](../../labs/P105/optional_upstream/sdk_demo.py) · [官方例子](https://github.com/bulletphysics/bullet3/blob/d3afe76132fc76b0f9b2359cbaef47a3766e7fbb/examples/pybullet/examples/jacobian.py) |

独立运行只操作虚拟物理客户端。发布课程脚本时可引用上游许可和文件链接，仓库、发行 wheel、构建产物和非本项目的数据留在各自目录。 [实验范围](EXPERIMENT.md)
