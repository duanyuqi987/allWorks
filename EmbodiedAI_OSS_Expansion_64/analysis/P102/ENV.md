# P102 环境与发行版锁

宿主 Ubuntu 22.04.5 x86_64。L0 使用系统 Python 3.10。L1 选择上游 R2025a Linux x86_64 便携包，运行提交为 `c6793d8f7230a311c4bc2a3101d9f1a8bc0aa01b`。Ubuntu 22.04 是该发布支持的平台之一。 [官方发行包](https://github.com/cyberbotics/webots/releases/tag/R2025a) [对应安装说明](https://cyberbotics.com/doc/guide/installation-procedure?version=R2025a)

运行入口使用已有 Jammy 容器、容器内 Xvfb、Mesa 软件渲染与 Webots `--no-rendering`。实际 `--sysinfo` 输出为 Webots R2025a、Mesa llvmpipe、OpenGL 4.5。容器限制 3 核和 4 GiB、使用普通用户和独立网络命名空间。Xvfb 的 UNIX 套接字具有容器内专用临时挂载。`worlds` 和 `controllers` 先复制到本次容器的临时目录，输出写到该次运行目录。 [环境实测](../../runs/W50/P102/20261230T063204Z-env.ejEwU0/stdout.log) [便携包校验](../../envs/P102/R2025a/archive.sha256) [环境锁](../../labs/P102/requirements.lock) [运行入口](../../labs/P102/setup.sh)
