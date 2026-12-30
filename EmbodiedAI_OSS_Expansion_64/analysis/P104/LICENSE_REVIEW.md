# P104 Drake 许可核查

| 范围 | 已核对的边界 |
| --- | --- |
| Drake 根源码 | `LICENSE.TXT` 为 BSD 三条款文本，分发条件包括保留版权与免责声明，以及限制用贡献者名称作背书。GitHub 机器字段为 `NOASSERTION`，以许可文本为准。 [固定许可](https://github.com/RobotLocomotion/drake/blob/778ac9e2147ae4b9053db8489196f9d38cd5d9ad/LICENSE.TXT) |
| Python wheel | 上游发行 wheel 带有第三方组件，Drake 安装页说明预编译包包含 SNOPT，使用 MOSEK 需要自己的许可。此处课程求解器选择 OSQP。 [安装页的求解器说明](https://drake.mit.edu/pip.html) · [发行文件](https://pypi.org/project/drake/1.51.1/#files) |
| 场景、权重与个人数据 | 摆杆数值案例使用代码生成的状态与参数。仓内 URDF 与其中引用的外部资产需以各文件的许可为准，公开仓库访问权不等同于全部资产分发许可。 [上游摆杆 URDF](https://github.com/RobotLocomotion/drake/blob/778ac9e2147ae4b9053db8489196f9d38cd5d9ad/examples/pendulum/Pendulum.urdf) |

课程代码和依赖清单独立在 `labs/P104`，wheel 缓存在 `cache/P104`。本次 CPU 案例涉及本地数值计算，无付费后端或真实设备。 [实验范围](EXPERIMENT.md)
