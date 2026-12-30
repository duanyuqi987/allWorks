# P114 Pinocchio 源码与依赖

固定提交 `80621ed3260e4c3d86b33bd366139c547a7b9fd1`。本次使用真正的 Linux CPython 3.12 Pinocchio 4.1.0 发行轮包。Boost 等依赖经过 PyPI 发布 SHA-256 校验，从独立目录离线安装，`pip check` 通过。 [依赖版本](../../labs/P114/wheels.lock) · [环境证据](../../runs/W54/P114/20261230T070716Z-env.jMZVzt/stdout.log)

关节构型和速度先通过运动学树递推。RNEA 从位置、速度和加速度得到广义力，ABA 从相同位置、速度和外加广义力计算加速度。CRBA 单独计算关节空间质量矩阵。本次所有函数均在用户态 CPU 上通过 Pinocchio Python 绑定调用。 [RNEA 实现](https://github.com/stack-of-tasks/pinocchio/blob/80621ed3260e4c3d86b33bd366139c547a7b9fd1/include/pinocchio/src/algorithm/rnea.hxx) · [ABA 实现](https://github.com/stack-of-tasks/pinocchio/blob/80621ed3260e4c3d86b33bd366139c547a7b9fd1/include/pinocchio/src/algorithm/aba.hxx)
