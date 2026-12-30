# P106 SAPIEN 环境

Ubuntu 22.04.5 x86_64，使用只读 `point2pose` 的 Python 3.11.16 和项目私有 `envs/P106/venv`。安装包为官方 PyPI `sapien-3.0.3-cp311-cp311-manylinux_2_28_x86_64.whl`，51,304,469 字节，PyPI 发布 SHA-256 为 `9a5eb4dc2efdf9b451cdd77a955d45578a5d81474d4e98089bbc36eeb4a07e45`。 [PyPI 版本](https://pypi.org/project/sapien/3.0.3/#files) · [GitHub 版本](https://github.com/haosulab/SAPIEN/releases/tag/3.0.3)

PhysX 物理步骤用 CPU。工作站 RTX 5080 的 CUDA 驱动为 `595.112.13`，本次 NVIDIA Vulkan ICD 的 `vkCreateInstance` 返回 `-9`，原版样例因此无法初始化该渲染设备。对照实测选择现有 Mesa llvmpipe（LLVM `15.0.7`）的软件 Vulkan，原版离屏样例和课程 RGB-D 都通过。案例进程单独清除 `DISPLAY`、`WAYLAND_DISPLAY`，运行阶段用用户和网络命名空间隔离。 [NVIDIA Vulkan 探针](../../runs/W51/P106/20261230T071313Z-env.REssZa/stderr.log) · [原版首次失败](../../runs/W51/P106/20261230T071214Z-official.s5CION/stderr.log) · [软件渲染实测](../../runs/W51/P106/20261230T071355Z-official.YKXQ2R/stderr.log)

运行 probe 逐项核对 wheel 的有效依赖与实际版本。私有环境安装来自已按发行摘要校验的本地 wheel，NumPy `2.1.3` 和 OpenCV `4.11.0.86` 沿用只读底座。 [发行摘要](../../runs/W51/P106/20261230T070900Z-env.2QW7xU/assets.sha256) · [安装和依赖检查](../../runs/W51/P106/20261230T071200Z-env.Ysb13z/stdout.log)

从增量根目录准备环境。

```bash
cd /media/ps/lanyuebot/ThirdWorks/allWorks/EmbodiedAI_OSS_Expansion_64
/home/ps/anaconda3/envs/point2pose/bin/python -m venv --system-site-packages envs/P106/venv
PIP_CACHE_DIR="$PWD/cache/P106/pip" envs/P106/venv/bin/python -m pip install --only-binary=:all: --no-deps \
    transforms3d==0.4.2 pyperclip==1.11.0 importlib-resources==6.5.2 setuptools==80.9.0
bash scripts/run-check.sh P106 env 520 -- /usr/bin/python3 "$PWD/../tools/fetch-public-ranges.py" \
    'https://files.pythonhosted.org/packages/8e/dd/78e25ff9733bbe0dcdc5ea6c06e2dbeb73e696f0f43e946711110fa279fc/sapien-3.0.3-cp311-cp311-manylinux_2_28_x86_64.whl' \
    sapien-3.0.3-cp311-cp311-manylinux_2_28_x86_64.whl \
    51304469 9a5eb4dc2efdf9b451cdd77a955d45578a5d81474d4e98089bbc36eeb4a07e45
envs/P106/venv/bin/python -m pip install --no-index --no-deps assets/P106/sapien-3.0.3-cp311-cp311-manylinux_2_28_x86_64.whl
bash scripts/run-check.sh P106 build 120 -- /usr/bin/python3 "$PWD/labs/P106/prepare-source.py"
```
