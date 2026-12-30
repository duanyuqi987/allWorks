# P105 Bullet3 环境

实际工作站为 Ubuntu 22.04.5 x86_64，系统 Python 3.10.12，glibc 2.35。PyBullet 3.2.7 提供 CPython 3.10 的 `manylinux_2_17_x86_64` wheel。独立 `envs/P105/venv` 使用二进制包锁，`cache/P105/wheels` 保留已核对摘要的安装输入。 [工作站记录](../../reports/00_env.md) · [PyPI 发行文件](https://pypi.org/project/pybullet/3.2.7/#files) · [依赖锁](../../labs/P105/requirements.lock)

该 wheel 的元数据未声明 NumPy。仅安装 PyBullet 时实际导入报 `numpy._core.multiarray failed to import`，加入 `numpy==2.2.6` 后导入、`pip check` 和 DIRECT 案例均通过。环境与旧课题 P012 的 Python 环境分别管理。 [安装日志](../../runs/W51/P105/20261230T063219Z-env.Dpuj1K/stdout.log) · [运行日志](../../runs/W51/P105/20261230T063233Z-official.FSyjPv/stdout.log)

PyBullet 案例以 `p.DIRECT` 在进程内连接物理服务器，使用 1/240 秒时步，由脚本明确调用 `stepSimulation`。基础物体均来自程序生成的图元，不依赖第三方网格、ROS、桌面窗口或真实设备。 [项目 README](https://github.com/bulletphysics/bullet3#readme)

原生碰撞测试补齐 329 个固定 Git 对象对应的源码文件，独立检出到 `cache/P105/collision-source-<commit>/`。在 `envs/P105/native-collision/<commit>/` 用 GCC 12.3.0 和 CMake 4.5.1 编译。入口仅调用上游 `LinearMath`、GoogleTest 1.7.0 与 `Test_Collision` 的原始构建文件，使用 `CMAKE_POLICY_VERSION_MINIMUM=3.5` 兼容较早的 CMake 声明。 [固定源码范围](../../runs/W51/P105/20261230T063610Z-build.BCHtC8/collision-source.json) · [构建入口](../../labs/P105/optional_upstream/collision/CMakeLists.txt) · [构建输出](../../runs/W51/P105/20261230T063644Z-build.f0M6JV/stdout.log)

```bash
cd /media/ps/lanyuebot/ThirdWorks/allWorks/EmbodiedAI_OSS_Expansion_64
bash labs/P105/setup.sh --fetch
bash labs/P105/setup.sh
```

`--fetch` 用于从 PyPI 补缓存，缓存已齐时直接执行第二条。运行命令和证据见 [实验记录](EXPERIMENT.md)。
