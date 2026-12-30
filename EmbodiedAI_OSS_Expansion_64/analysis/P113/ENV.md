# P113 独立 Isaac Gym 环境复查

实测解释器 3.10.12、3.10.20、3.12.13 均未找到 `isaacgym`。当前宿主 RTX 5080 的 CUDA 已通过原路线 PyTorch 验证。NVIDIA 的独立预览版下载需要接受发行许可，官方归档列出的解释器为 Python 3.6–3.8。NVIDIA 开发者论坛对 RTX 5080 的旧版 GPU PhysX 内核缺失有明确说明。

[本机探针](../../runs/W53/P113/20261230T072427Z-env.opbhHz/stdout.log) · [发行归档](https://developer.nvidia.com/isaac-gym/download) · [Blackwell 兼容讨论](https://forums.developer.nvidia.com/t/isaac-gym-preview-4-incompatible-with-rtx-5080-blackwell-sm-120-libphysxgpu-64-so-missing-sm-120-kernels/367941)

官方仿真回放、上游测试和课程自动化等待同版运行时，当前阶段的实际退出码为 1。
