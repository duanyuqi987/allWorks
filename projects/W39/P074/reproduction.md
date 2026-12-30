# P074 PaddleOCR 官方通用 OCR 用例

## 环境与数据

上游提交 5cf92330404ea5860077b488557bdce2268e980e 与官方 v3.8.0 标签一致。课程用系统 Python 3.10.12、PaddlePaddle 3.3.1 CPU、PaddleX 3.8.0，并从这一提交构建 PaddleOCR。两个 PP-OCRv6 tiny 权重以官方 Paddle 推理包发布，使用本地显式目录。 [固定版本](https://github.com/PaddlePaddle/PaddleOCR/tree/v3.8.0) · [源码许可](https://github.com/PaddlePaddle/PaddleOCR/blob/5cf92330404ea5860077b488557bdce2268e980e/LICENSE) · [官方模型清单](https://github.com/PaddlePaddle/PaddleOCR/blob/5cf92330404ea5860077b488557bdce2268e980e/docs/version3.x/pipeline_usage/OCR.en.md#L151)

官方通用 OCR 图片实际编码为 JPEG，文件名为 general_ocr_002.png，像素为 896×528。结果记录识别区域数、分数和公开票面通用字段。模型包和样例均保存在本地，正式运行保留输入 SHA-256。 [官方样例入口](https://www.paddleocr.ai/latest/en/version3.x/pipeline_usage/OCR.html#22-python-script-integration) · [资产摘要](../../../runs/W39/P074/20261230T020128Z-env.DGTmLQ/assets.sha256)

~~~bash
cd /media/ps/lanyuebot/ThirdWorks/allWorks
bash tools/run-check.sh W39 P074 env 520 -- bash "$PWD/projects/W39/P074/fetch_assets.sh"
bash tools/run-check.sh W39 P074 env 750 -- bash "$PWD/projects/W39/P074/deploy.sh"
bash projects/W39/P074/verify.sh official
bash projects/W39/P074/verify.sh upstream-test
bash projects/W39/P074/verify.sh contract
~~~

## 自动化验收输入

正向用例依次运行 PP-OCRv6 tiny 检测和识别，检查识别结果与四边形像素坐标一一对应。空白负样本检查无文字时的区域数量。独立上游测试覆盖多语言字符分词。CPU 采用 4 个线程，关闭文档方向、展平、文本行方向模型和 oneDNN 以保持本轮设置一致。 [案例实现](run_case.py) · [上游字符断言](https://github.com/PaddlePaddle/PaddleOCR/blob/5cf92330404ea5860077b488557bdce2268e980e/tests/ppocr/test_rec_postprocess.py#L41)

## 本机实跑结果

| 入口 | 识别区域 | 通用字段 | 平均识别分数 | 当前样例耗时 |
| --- | ---: | --- | ---: | ---: |
| 官方两模型图像用例 | 33 | 登机牌、BOARDING、FLIGHT、GATE | 0.95446 | 0.473 s |
| 上游字符后处理 | 15 项测试通过 | 中文、数字、重音与分隔符均有覆盖 | — | 1.97 s |
| 独立课程对照 | 正图 33，空白图 0 | 正图四字段再次通过 | 0.95446 | 按单次输入记录 |

第一次直接安装在下载 pyclipper 时遇到网络超时。CPU 大依赖 PaddlePaddle 3.3.1 与 OpenCV contrib 4.10.0.84 改用固定的官方 PyPI 轮包分片续传，按发行 SHA-256 校验后安装。模型推理前的 Paddle CPU 张量测试返回两行两个 3.0。识别分数是模型输出，整图 CER 仍需带标注的课程样本。 [环境及轮包摘要](../../../runs/W39/P074/20261230T022610Z-env.witv99/wheels.sha256) · [官方案例结果](../../../runs/W39/P074/20261230T022624Z-official.z3EV44/metrics.json) · [上游测试日志](../../../runs/W39/P074/20261230T022630Z-upstream-test.UadwAZ/stdout.log) · [空白输入对照](../../../runs/W39/P074/20261230T022633Z-contract.OnhA9y/metrics.json)
