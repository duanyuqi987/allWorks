# P068 DSPy 源码学习记录

源码版本 `c4e2fbddae79fc6aa7a13b61095af98494dbb090`。用该版本创建课程独立 Python 3.12 环境，并使用 P056 的 CPU 模型服务。

1. Signature 通过 Pydantic 区分输入、输出和类型。颜色字段声明为 Literal，解析必须满足 red 或 blue。[签名](https://github.com/stanfordnlp/dspy/blob/c4e2fbddae79fc6aa7a13b61095af98494dbb090/dspy/signatures/signature.py#L285)
2. Predict.forward 规范化传给 LM 的参数，委托适配器生成消息，最后把补全转成 Prediction。这个流程将文本接口变成按字段取值的结果。[预测链](https://github.com/stanfordnlp/dspy/blob/c4e2fbddae79fc6aa7a13b61095af98494dbb090/dspy/predict/predict.py#L250)
3. JSONAdapter.parse 从补全提取 JSON，按字段注解解析值，非法的类型或缺少必填输出导致 AdapterParseError。[解析边界](https://github.com/stanfordnlp/dspy/blob/c4e2fbddae79fc6aa7a13b61095af98494dbb090/dspy/adapters/json_adapter.py#L123)
4. 上游签名测试覆盖名称冲突、字段注解、不可变签名修改及默认参数。课程另外给 JSONAdapter 输入超出枚举的 green 并断言拒绝。[上游断言](https://github.com/stanfordnlp/dspy/blob/c4e2fbddae79fc6aa7a13b61095af98494dbb090/tests/signatures/test_signature.py#L103)
