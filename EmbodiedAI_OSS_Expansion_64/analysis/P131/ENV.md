# P131 CPU 环境

使用本工作站已有 Python 3.10 与 PyTorch `2.12.0+cu130` 底座，在增量区的 `envs/P131/conda-overlay` 建立覆盖环境。运行器通过 `CUDA_VISIBLE_DEVICES=` 禁用 GPU，训练张量和测试均在 CPU。

初次整套上游测试的 10 项 ONNX 导出失败，同一基础环境的 ONNXScript 0.5.7 缺 PyTorch 2.11 导出接口。覆盖环境装入 ONNXScript 0.7.2、ONNX 1.23.2 和 Protobuf 7.37.1 后，基础环境继承的旧 W&B Python 描述符仍不兼容。课程运行器局部使用 Protobuf 的 Python 实现，保持共享 Conda 环境原样。 [失败日志](../../runs/W60/P131/20261230T064422Z-upstream-test.ZIKslW/stdout.log) · [复跑环境证据](../../runs/W60/P131/20261230T065027Z-env.UEhnPF/stdout.log)

~~~bash
cd EmbodiedAI_OSS_Expansion_64
work="$PWD/envs/P131/conda-overlay"
/home/ps/anaconda3/envs/isaaclab/bin/python -m venv --system-site-packages "$work"
"$work/bin/python" -m pip install --no-build-isolation --no-deps "$PWD/repos/P131"
"$work/bin/python" -m pip install pytest==9.2.0 onnxscript==0.7.2 onnx==1.23.2 protobuf==7.37.1
~~~
