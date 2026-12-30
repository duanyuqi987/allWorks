# P074 PaddleOCR 源码学习记录

本实验固定 PaddleOCR 提交 `5cf92330404ea5860077b488557bdce2268e980e`，搭配 PaddleX 3.8.0 的 OCR 流水线。案例使用 PP-OCRv6 tiny 的检测与识别两个模型。 [官方流水线使用说明](https://github.com/PaddlePaddle/PaddleOCR/blob/5cf92330404ea5860077b488557bdce2268e980e/docs/version3.x/pipeline_usage/OCR.en.md#L1286)

1. `PaddleOCR` 接受检测与识别模型名、目录及三类可选校正参数。覆盖项写入 PaddleX 的 `SubModules.TextDetection` 和 `SubModules.TextRecognition`。显式目录让模型选择与权重摘要可以独立复核。 [流水线参数](https://github.com/PaddlePaddle/PaddleOCR/blob/5cf92330404ea5860077b488557bdce2268e980e/paddleocr/_pipelines/ocr.py#L66) · [配置分发](https://github.com/PaddlePaddle/PaddleOCR/blob/5cf92330404ea5860077b488557bdce2268e980e/paddleocr/_pipelines/ocr.py#L247)
2. `_build_paddle_static_engine_config` 根据设备组装 Paddle 静态引擎选项。CPU 路径读取线程数和 oneDNN 配置。流水线工厂合并模板配置和覆盖项，依赖异常通过显式错误提示向调用方传递。 [引擎选项](https://github.com/PaddlePaddle/PaddleOCR/blob/5cf92330404ea5860077b488557bdce2268e980e/paddleocr/_common_args.py#L77) · [流水线工厂](https://github.com/PaddlePaddle/PaddleOCR/blob/5cf92330404ea5860077b488557bdce2268e980e/paddleocr/_pipelines/base.py#L102)
3. `predict_iter` 将图像和每次调用的阈值转发给 PaddleX，`predict` 将迭代式结果收集为列表。矩形以输入图像的像素坐标表示，文本与置信度按区域索引对齐。 [预测入口](https://github.com/PaddlePaddle/PaddleOCR/blob/5cf92330404ea5860077b488557bdce2268e980e/paddleocr/_pipelines/ocr.py#L179)

上游提供字符后处理单测，覆盖中文、重音字符、数字以及分隔符。课程另对齐官方 OCR 图片的字段标签、框和分数，并检查空白图的检测输出。 [上游字符单测](https://github.com/PaddlePaddle/PaddleOCR/blob/5cf92330404ea5860077b488557bdce2268e980e/tests/ppocr/test_rec_postprocess.py#L41) · [课程断言](run_case.py)
