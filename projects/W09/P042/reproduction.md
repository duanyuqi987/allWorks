# P042 FoundationPose 环境和复现

## 2026-12-30 工作站初查

识别到 RTX 5080（PCI 10de:2c02）。活动内核 6.8.0-149-generic 未绑定 NVIDIA 模块，nvidia-smi 退出 9。NoNewPrivs=1 阻止本会话提权，驱动尚未安装。
Ubuntu 推荐的 620 Open DKMS 依赖模拟通过，当前活动内核配套的预编译模块存在依赖冲突。模型、数据和上游源码入口见同目录的源码导读。[完整排查及原始证据](../../../reports/nvidia-driver-20261230.md) · [GPU 验收清单](../../../reports/gpu-prerequisites.md)

## 2026-12-30 CUDA 复验

驱动恢复后，项目在 Ubuntu 22.04.5 x86_64 用 RTX 5080、驱动 `595.112.13`、Python `3.11.16`、PyTorch `2.7.0+cu128` 和 GPU 原生 `sm_120` 环境运行。项目环境复用已有只读 `point2pose`，新增依赖只落 `envs/P042/venv`，编译器来自 NVIDIA CUDA `12.8.1` 发行组件并逐包校验摘要。`nvdiffrast` `v0.3.5` 的首次编译需要 PyTorch 所用的 cuBLAS、cuSPARSE 和 cuSOLVER 头文件。接入后用私有 Ninja `1.13.2` 冷编译真实 GPU 插件，32×32 三角形渲染覆盖 128 像素。 [PyTorch 和 Warp 探针](../../../runs/W09/P042/20261230T064844Z-env.rPHuV6/stdout.log) · [渲染插件首次编译](../../../runs/W09/P042/20261230T065303Z-env.klRVg1/stderr.log) · [渲染复验](../../../runs/W09/P042/20261230T070106Z-env.coj6DC/stdout.log)

`mycpp` 用 CMake 编译姿态聚类。PyTorch3D `v0.7.9` 采用 CPU 原生扩展编译，本案调用的旋转和 SE(3) 转换在传入的 CUDA 张量上通过 PyTorch 运算。模型渲染走 `nvdiffrast`，深度滤波由 Warp `1.14.0` 执行。BundleSDF 和模型无关路径所需的 `mycuda`、Kaolin 不在本次用例范围内。 [mycpp 构建](../../../runs/W09/P042/20261230T065612Z-build.7mf6xX/stdout.log) · [PyTorch3D 构建](../../../runs/W09/P042/20261230T065134Z-build.iK0Xct/stdout.log)

从同一工作站重建已有 CUDA 底座上的项目层时，可执行以下步骤。编译环境和 Python 版本见 [环境锁](lock.json)。实测 Warp 复用了工作站已安装的同一版官方通用 wheel，复现时也可从 PyPI 取得。 [Warp 本机来源](../../../runs/W09/P042/20261230T064719Z-env.JJ7xBf/warp-local-source.json)

```bash
/home/ps/anaconda3/envs/point2pose/bin/python -m venv --system-site-packages envs/P042/venv
fp_python="$PWD/envs/P042/venv/bin/python"
PIP_CACHE_DIR="$PWD/cache/P042/pip" "$fp_python" -m pip install --only-binary=:all: \
    numpy==2.1.3 h5py==3.15.1 ruamel.yaml==0.18.16 transformations==2025.8.1 \
    pybind11==2.13.6 warp-lang==1.14.0 ninja==1.13.2
PATH="$PWD/envs/P042/venv/bin:$PATH" PYTORCH3D_FORCE_NO_CUDA=1 FORCE_CUDA=0 MAX_JOBS=4 "$fp_python" -m pip install \
    --no-build-isolation --no-deps 'git+https://github.com/facebookresearch/pytorch3d.git@33824be3cbc87a7dd1db0f6a9a9de9ac81b2d0ba'
"$fp_python" -m pip install --no-build-isolation --no-deps \
    'git+https://github.com/NVlabs/nvdiffrast.git@20c4135fda78ae29d7658bea28b6c1d5b5e103e5'
bash tools/run-check.sh W09 P042 fetch 900 -- /usr/bin/python3 "$PWD/projects/W09/P042/fetch-payloads.py" cuda
bash tools/run-check.sh W09 P042 env 180 -- bash "$PWD/projects/W09/P042/install-cuda.sh"
```

### 官方输入和复跑

上游 README 链接的 `mustard0.zip` 为 361,834,406 字节。这里保留官方前两帧、对应深度、首帧掩膜、相机内参和对象网格附件共九个原始成员，均使用 ZIP 目录 CRC 检查并记录本地 SHA-256。权重目录由官方 `refiner` 和 `scorer` 两组配置和模型组成，模型权重仍保留在本地 `assets/P042`。上游软件许可证 §3.3 限定为非商业研究和评估用途。 [官方资源说明](https://github.com/NVlabs/FoundationPose/blob/a1b694b83e633c2cb6115b9063d940a687759392/readme.md#data-prepare) · [原始成员清单](../../../runs/W09/P042/20261230T065134Z-fetch.7osYq7/mustard-inputs.json) · [许可证](https://github.com/NVlabs/FoundationPose/blob/a1b694b83e633c2cb6115b9063d940a687759392/LICENSE)

从课程根目录使用已安装环境执行如下命令。已有数据可复用，仅缺失时运行对应下载步骤。

```bash
bash tools/run-check.sh W09 P042 fetch 1200 -- /usr/bin/python3 "$PWD/projects/W09/P042/fetch-payloads.py" weights
bash tools/run-check.sh W09 P042 fetch 600 -- /usr/bin/python3 "$PWD/projects/W09/P042/prepare-mustard.py"
bash tools/run-check.sh W09 P042 build 180 -- bash "$PWD/projects/W09/P042/prepare-source.sh"
bash tools/run-check.sh W09 P042 official 540 -- bash "$PWD/projects/W09/P042/run-short-demo.sh"
```

运行副本来自固定 Git 提交。执行原版 `run_demo.py`，使用首帧掩膜初始化，保持默认注册和跟踪细化次数 `5`、`2`。`--debug 0` 关闭 GUI。运行脚本为每次检查建立单独的输出目录和本地临时挂载，并在无网络命名空间中执行推理。检查脚本要求首帧完成候选打分、第二帧完成跟踪，随后按时间戳校验两份对象到相机的 4×4 矩阵。

### 官方两帧实测

2026-12-30 15:05:29 开始，36 秒后退出码为 `0`。`check_env.py --demo-data` 复跑也退出 `0`，两组权重、网格及核心模块检查均通过。 [官方命令](../../../runs/W09/P042/20261230T070529Z-official.uM3Ggk/argv.sh) · [正式退出码](../../../runs/W09/P042/20261230T070529Z-official.uM3Ggk/exit-code.txt) · [上游安装自检](../../../runs/W09/P042/20261230T070552Z-upstream-test.ECEHgH/stdout.log) · [权重来源及本地摘要](../../../runs/W09/P042/20261230T065724Z-fetch.WEcduP/payloads.json)

| 帧和阶段 | 实测结果 | 原始产物 |
| --- | --- | --- |
| `1581120424100262102` 注册 | 首帧掩膜内 2,647 个有效深度像素，252 个候选完成细化和评分。对象原点相机坐标 Z 为 0.801700 m。 | [位姿矩阵](../../../runs/W09/P042/20261230T070529Z-official.uM3Ggk/demo/ob_in_cam/1581120424100262102.txt) |
| `1581120424148532296` 跟踪 | 完成两次细化。对象原点相机坐标 Z 为 0.802154 m，帧间平移 0.4902 mm，旋转 1.4748°。 | [位姿矩阵](../../../runs/W09/P042/20261230T070529Z-official.uM3Ggk/demo/ob_in_cam/1581120424148532296.txt) |

两矩阵均通过有限性、齐次末行、旋转正交性、行列式和正深度断言。帧间量为相邻输出差。位姿精度、长序列和遮挡恢复需要另有标注或完整时序验证。 [指标 JSON](../../../runs/W09/P042/20261230T070529Z-official.uM3Ggk/metrics.json) · [原版推理日志](../../../runs/W09/P042/20261230T070529Z-official.uM3Ggk/stderr.log)

### 合成输入回归

真实 C++ 扩展将四个候选聚类为三个，Warp CUDA 腐蚀把孤立离群值置零，中心像素反投影得到 `[0.01, 0.012, 0.6] m`。空掩膜的注册返回单位矩阵，随后跟踪拒绝尚未初始化的状态。 [课程断言日志](../../../runs/W09/P042/20261230T065612Z-contract.Vf2QtQ/stdout.log)
