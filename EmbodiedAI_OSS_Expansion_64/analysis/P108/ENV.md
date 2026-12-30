# P108 环境

主检出的 Robosuite 1.5.2 要求 MuJoCo `>=3.3.0,<3.10`。本次机器已有 Robosuite 1.5.0 和 MuJoCo 3.2.6。实跑使用后者，版本由包的 `direct_url.json` 与上游 `refs/tags/v1.5.0` 对齐到 `1a8701b90c07c6595ace4af9935d7c5ebe1baed3`。主检出源码解析、同 blob 测试脚本和发行版运行分别有证据。 [固定提交的依赖清单](https://github.com/ARISE-Initiative/robosuite/blob/5ce6643f3092639d08f7b0f90ed1c6a84f50552c/setup.py#L18-L40) [版本探针](../../runs/W52/P108/20261230T064932Z-env.IeDFNf/result.json)

Ubuntu 22.04.5 主机上使用 Python 3.10.20、NumPy 1.23.3。课程脚本在私有网络及挂载命名空间内以只读方式重用已安装的 Conda 前缀。控制器及物体模型均从该发行包读取，图形后端和相机观测关闭，缓存和临时文件定向到本次运行目录。日志中的 `robosuite_models` 与基于 Mink 的 GR1 控制器导入警告涉及可选组件。本次 Panda 运行及回放通过。 [依赖版本记录](../../envs/P108/runtime.lock.json) [只读挂载记录](../../runs/W52/P108/20261230T065147Z-official.d0CG5g/mounts.txt)

[按阶段运行](../../labs/P108/README.md)
