# P040 VGGT 双视图 CPU 复现

## 环境与资产

锁定仓库源码运行在 Ubuntu 22.04.5、系统 Python 3.10.12、PyTorch 2.7.1+cpu 和 torchvision 0.22.1+cpu。双视图输入采用原始示例图像。CPU 路径用 PyTorch inference_mode，直接调用官方模型的图像预处理和前向方法。 [官方快速开始](https://github.com/facebookresearch/vggt/blob/a288dd0f14786c93483e45524328726ab7b1b4ce/README.md#L57) · [已部署依赖](../../../runs/W10/P040/20261230T013209Z-env.uGLEr7/pip-freeze.txt)

模型用 Meta 公开发布的 VGGT-1B safetensors，模型修订 860abec7937da0a4c03c41d3c269c366e82abdf9，5,026,367,224 字节，发行 SHA-256 为 f164acf60724910d8fe1578bb499d800850c7bb0948db7555c413f9fbe60467e。公开原版权重的模型卡标注 CC BY-NC 4.0，用于本机课程复现。图像固定为上游 kitchen 示例的 00.png 和 01.png。 [模型卡](https://huggingface.co/facebook/VGGT-1B/tree/860abec7937da0a4c03c41d3c269c366e82abdf9)

~~~bash
cd /media/ps/lanyuebot/ThirdWorks/allWorks
bash tools/run-check.sh W10 P040 env 600 -- bash "$PWD/projects/W10/P040/deploy.sh"
bash tools/run-check.sh W10 P040 env 2200 -- \
    /home/ps/anaconda3/envs/lanyue-vla-dev/bin/python "$PWD/projects/W10/P040/fetch_model.py" \
    https://huggingface.co/facebook/VGGT-1B/resolve/860abec7937da0a4c03c41d3c269c366e82abdf9/model.safetensors \
    "$PWD/assets/P040/model.safetensors" 5026367224 \
    f164acf60724910d8fe1578bb499d800850c7bb0948db7555c413f9fbe60467e --workers 12 --subchunk-mib 8
bash projects/W10/P040/verify.sh official
bash projects/W10/P040/verify.sh contract
~~~

## CPU 检查

已用实装模型在主机上核对发行文件头中的 1,797 个参数张量形状。已知单位相机与常深度的像素重投影对照误差为 0。双图用例记录网络输出的深度、点图、内外参和预测点图重投影分布。另用深度反投影再重投影做代数一致性检查。两个误差衡量的是模型内部数据的一致性，现场标定精度需要独立真值。 [权重结构及投影对照](../../../runs/W10/P040/20261230T015023Z-env.4MmgyW/stdout.log)

真实权重在 CPU 上处理两张 518×350 的官方图像，输出正深度范围 0.53504 至 2.65890 和两组相机内外参。点图重投影误差中位数 0.9440 px，P95 为 8.8790 px。使用同一相机反投影深度再回到图像，P95 为约 0.0000574 px。模型构造、载入权重与前向合计 24.04 s。输出的几何长度沿用模型场景尺度。 [运行指标](../../../runs/W10/P040/20261230T022721Z-official.bZUkyd/metrics.json) · [深度、点图和相机数组](../../../runs/W10/P040/20261230T022721Z-official.bZUkyd/prediction.npz) · [权重 SHA-256 验收](../../../runs/W10/P040/20261230T022609Z-env.Ifx8fs/assets.sha256)

独立进程复跑产生逐字节相同的几何输出文件。空图与未知预处理模式均返回预期的 ValueError，输出旋转正交性、正深度和张量尺寸通过断言。锁定提交没有独立的上游测试套件覆盖该案例。 [复跑结果](../../../runs/W10/P040/20261230T022907Z-contract.MzjAdd/metrics.json) · [异常对照日志](../../../runs/W10/P040/20261230T022907Z-contract.MzjAdd/stdout.log)
