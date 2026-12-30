# W19 P030 Holosoma 源码分析

固定提交 `2d1b39bf761a8c4e9eac9b0594a34da493c41dfd`，跟读 `g1-29dof-loco` 的原生 C++ CPU 推理。 [上游源码](https://github.com/amazon-far/holosoma/tree/2d1b39bf761a8c4e9eac9b0594a34da493c41dfd)

| 源码位置 | 实际输入输出 |
| --- | --- |
| `src/holosoma_inference/holosoma_cpp/apps/ExampleApp.cpp:18,41` | 官方 C++ 可执行程序读取预设和检查点，以单位四元数和零关节速度/位置构造 `RobotState`，在 50 Hz 运行 100 次。应用自己提供时钟，并在最后打印一个关节值及增益。 [官方示例](https://github.com/amazon-far/holosoma/blob/2d1b39bf761a8c4e9eac9b0594a34da493c41dfd/src/holosoma_inference/holosoma_cpp/apps/ExampleApp.cpp#L18) |
| `src/holosoma_inference/holosoma_cpp/src/api.cpp:49,113,124` | `Policy` 加载并校验 YAML 配置，创建推理所需的 `OfflineInterface`、速度和命令提供者。`step_state()` 设置状态并推进步态相位，再读取离线接口产生的 `JointCommand`。 [原生 API](https://github.com/amazon-far/holosoma/blob/2d1b39bf761a8c4e9eac9b0594a34da493c41dfd/src/holosoma_inference/holosoma_cpp/src/api.cpp#L113) |
| `src/holosoma_inference/holosoma_cpp/src/policy.cpp:283` 与 `src/holosoma_inference/holosoma_cpp/src/locomotion_policy.cpp:56` | 状态关节宽度与预设一致后构造机器人状态、历史动作和步态观察，推理输出经过缩放、限幅与默认姿态转换成绝对关节位置及增益。 [策略处理](https://github.com/amazon-far/holosoma/blob/2d1b39bf761a8c4e9eac9b0594a34da493c41dfd/src/holosoma_inference/holosoma_cpp/src/policy.cpp#L283) |
| `src/holosoma_inference/holosoma_cpp/src/onnx_model.cpp:55,162,242` | `OrtBackend` 载入真实 FastSAC `ONNX`，读取图输入输出表并保存缓冲区。`OnnxModel::run()` 调用所选后端，本次原生 ONNX Runtime CPU。 [后端入口](https://github.com/amazon-far/holosoma/blob/2d1b39bf761a8c4e9eac9b0594a34da493c41dfd/src/holosoma_inference/holosoma_cpp/src/onnx_model.cpp#L55) |
