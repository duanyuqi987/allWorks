# P097 MuJoCo Warp 环境

复用原课程 P018 已存在的只读解释器与 Python 包。该环境提供 MuJoCo Core `4.2.1.dev1046245662`、Warp `1.20.0` 和 pytest。执行时 `PYTHONPATH` 指向本课程固定的 MuJoCo Warp 源码，Warp 内核缓存位于 `cache/P097/warp`。CPU 与 CUDA 设备探针均可用，CUDA 设备为 RTX 5080，计算能力 `sm_120`。 [实机环境](../../runs/W49/P097/20261230T065646Z-env.HnkA33/stdout.log)
