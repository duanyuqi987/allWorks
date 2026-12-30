# P105 Bullet3 环境

实际工作站为 Ubuntu 22.04.5 x86_64，系统 Python 3.10.12，glibc 2.35。PyBullet 3.2.7 提供 CPython 3.10 的 `manylinux_2_17_x86_64` wheel。独立 `envs/P105/venv` 使用二进制包锁，`cache/P105/wheels` 保留已核对摘要的安装输入。 [工作站记录](../../reports/00_env.md) · [PyPI 发行文件](https://pypi.org/project/pybullet/3.2.7/#files) · [依赖锁](../../labs/P105/requirements.lock)

PyBullet 案例以 `p.DIRECT` 在进程内连接物理服务器，使用 1/240 秒时步，由脚本明确调用 `stepSimulation`。基础物体均来自程序生成的图元，不依赖第三方网格、ROS、桌面窗口或真实设备。 [项目 README](https://github.com/bulletphysics/bullet3#readme)

上游 C++ 目标为 `App_HelloWorld` 和 `Test_Collision`。构建输出放在 `envs/P105/native/<commit>/`，CMake 4 通过 `CMAKE_POLICY_VERSION_MINIMUM=3.5` 兼容项目较早的 CMake 声明。C++ 构建选择无图形、无网络库的目标，保留仓库原始源码。 [构建脚本](../../labs/P105/optional_upstream/build-native.sh)

```bash
cd /media/ps/lanyuebot/ThirdWorks/allWorks/EmbodiedAI_OSS_Expansion_64
bash labs/P105/setup.sh --fetch
bash labs/P105/setup.sh
```

`--fetch` 用于从 PyPI 补缓存，缓存已齐时直接执行第二条。运行命令和证据见 [实验记录](EXPERIMENT.md)。
