# P035 官方案例复现

CPU 图像掩膜与车辆视频复跑 2 次。连续 6 帧保持对象 ID 1、掩膜面积 1592 至 1781 px²，课程断言 3 项。

用上游本地图像样例和原创短轨迹适配器，选择官方 SAM2.1 Hiera Tiny 权重与 P036 同一公开 Grounding DINO/BERT 资产。保持官方 truck.jpg 图像和 car、tire 提示。
视频样例取官方 tracking_car.mp4 的前六帧，用首帧置信度 0.6742 的 car 框作 box prompt，使用原版 propagate_in_video。独立复跑保持同样帧数与 ID。
可选 CUDA 连通域后处理未加载。六帧在同一对象上贯通，遮挡后重识别、全片 ID switch 和有标注的 mask IoU 有待进一步实跑。
锁定提交没有独立可收集单测目录。课程通过 COCO RLE 解码、视频 ID 与坐标变换三项断言检验已运行路径。

~~~bash
cd /media/ps/lanyuebot/ThirdWorks/allWorks
bash projects/W07/P035/verify.sh
~~~

[环境清单](../../../runs/W07/P035/20261229T100156Z-env.MqJZa4/pip-freeze.txt) · [正式运行日志](../../../runs/W07/P035/20261229T100610Z-official.NNbKkl/stdout.log) · [输入摘要](../../../runs/W07/P035/20261229T100610Z-official.NNbKkl/inputs.sha256) · [课程测试](../../../runs/W07/P035/20261229T100626Z-contract.ESCYUJ/stderr.log) · [官方图像与跟踪说明](https://github.com/IDEA-Research/Grounded-SAM-2/blob/b7a9c29f196edff0eb54dbe14588d7ae5e3dde28/README.md) · [图像 RLE](../../../runs/W07/P035/20261229T100600Z-official.4xZIqx/outputs/grounded_sam2_local_demo/grounded_sam2_local_image_demo_results.json) · [短追踪指标](../../../runs/W07/P035/20261229T100610Z-official.NNbKkl/tracking.json)
