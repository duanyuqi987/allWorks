# P036 官方案例复现

CPU 官方图像复跑两次均得到 cat(0.82) 与 dog(0.56)。高阈值输出为空，课程断言 3 项。

使用仓库样图 cat_dog.jpeg 和官方 demo/inference_on_a_image.py，选择 --cpu-only。只将预训练文本编码器配置改为同一版本的本地 BERT 路径，并保存原版返回的框和短语。
Grounding DINO 的公开 SwinT 权重与 BERT 文件分别验明来源和摘要。选择 PyTorch 2.7.1+cpu、TorchVision 0.22.1+cpu、Transformers 4.40.2。CUDA 专用算子未运行。
阈值 0.3 返回两个归一化框，阈值 1.0 返回空。模型加载状态显示 missing_keys 为空，有两项未使用权重键。完整 COCO AP 尚未测量。

~~~bash
cd /media/ps/lanyuebot/ThirdWorks/allWorks
bash projects/W06/P036/verify.sh
~~~

[环境清单](../../../runs/W06/P036/20261229T095237Z-env.JGK7bC/pip-freeze.txt) · [正式运行日志](../../../runs/W06/P036/20261229T100003Z-official.r6ouFE/stdout.log) · [输入摘要](../../../runs/W06/P036/20261229T100003Z-official.r6ouFE/inputs.sha256) · [课程测试](../../../runs/W06/P036/20261229T100017Z-contract.ykNQ3v/stderr.log) · [模型出处](https://github.com/IDEA-Research/GroundingDINO/releases/tag/v0.1.0-alpha) · [BERT 权重与许可](https://huggingface.co/google-bert/bert-base-uncased/tree/86b5e0934494bd15c9632b12f734a8a67f723594)
