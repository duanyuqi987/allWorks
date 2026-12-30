# P038 源码学习记录

上游提交 9e65e4dbe9568d23c546fcec53302b10445e109e。

- CLI 先加载模型和图像，使用 EXIF 焦距或模型估计。样例预估焦距约 3362.02 px。 [src/depth_pro/cli/run.py:33](https://github.com/apple-aiml-research/ml-depth-pro/blob/9e65e4dbe9568d23c546fcec53302b10445e109e/src/depth_pro/cli/run.py#L33)

- infer 用焦距将预测转换为米制深度并恢复到原始幅面。 [src/depth_pro/depth_pro.py:244](https://github.com/apple-aiml-research/ml-depth-pro/blob/9e65e4dbe9568d23c546fcec53302b10445e109e/src/depth_pro/depth_pro.py#L244)

- 读取图像方向和 EXIF，异常路径由真实文件缺失断言覆盖。修订版只有测试配置，未找到独立测试文件。 [src/depth_pro/utils.py:47](https://github.com/apple-aiml-research/ml-depth-pro/blob/9e65e4dbe9568d23c546fcec53302b10445e109e/src/depth_pro/utils.py#L47)
