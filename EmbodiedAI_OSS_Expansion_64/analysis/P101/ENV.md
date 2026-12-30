# P101 环境

| 项目 | 已验证配置 |
| --- | --- |
| 上游 Git 源码 | `release/6.3` 与 `v6.3.0` 匹配，`ad7eb074b8a3e46ba52ab48dd655369119a9d12c` |
| 本地执行运行包 | Isaac Sim `4.5.0.0`，随包 VERSION 为 `4.5.0-rc.36+release.19112.f59b3005.gl`，CPython 3.10.20 |
| 平台 | Ubuntu 22.04.5，glibc 2.35，RTX 5080，NVIDIA 595.112.13，PyTorch `2.12.0+cu130` |
| 执行模式 | Kit 无头且能枚举一个活动 Vulkan GPU。教学落体由 CPU PhysX 积分，CUDA 核心探针独立通过。 |
| 写入范围 | 项目 `envs/P101/isaacsim45` 存放 Kit、扩展副本、XDG 目录，阶段输出在 `runs/W50/P101`。 |

`verify.sh` 预设本机已授权 Isaac Sim 解释器 `/home/ps/anaconda3/envs/isaaclab/bin/python`。也可设置 `P101_ISAACSIM_PYTHON`、`P101_ISAACSIM_EXTENSIONS` 与 `P101_VULKAN_ICD`，分别指定发行包解释器、已授权的 4.5 扩展缓存和进程级 Vulkan ICD。缓存默认从 `$HOME/.local/share/ov/data/exts/v2` 复制进 P101 环境。Kit 只加载工作区配置及已安装扩展，注册表远程拉取关闭。 [环境脚本](../../labs/P101/run-runtime.sh) · [环境实测](../../runs/W50/P101/20261230T070812Z-env.Pd0DIo/stdout.log)

6.3 的官方 NVIDIA Python 索引提供 `6.3.0.0` 的 CPython 3.12 Linux x86_64 轮子，公开索引中的内核轮子约为 75.9 MB，完整运行还需要多组依赖和扩展缓存。本机 glibc 2.35 达到文档的 wheel 门槛，6.3 二进制安装与同版本运行尚未执行。 [6.3 Python 环境](https://docs.isaacsim.omniverse.nvidia.com/6.3.0/installation/install_python.html) · [NVIDIA kernel wheel 索引](https://pypi.nvidia.com/isaacsim-kernel/)
