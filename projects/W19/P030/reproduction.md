# W19 P030 Holosoma 复现

Ubuntu 22.04、CMake 4.5.1、GNU 12.3.0、ONNX Runtime 1.30.0 CPU。编译上游原生库、`ExampleApp` 和 GTest 测试。SDK、TensorRT 与硬件 runner 关闭。运行在私有网络命名空间，上游示例自身用合成 `RobotState` 走真实 FastSAC 检查点。 [官方原生库文档](https://github.com/amazon-far/holosoma/blob/2d1b39bf761a8c4e9eac9b0594a34da493c41dfd/src/holosoma_inference/docs/native-library.md#c)

| 阶段 | 结果 | 证据 |
| --- | --- | --- |
| 原生编译 | C++ Release 构建退出码 0。官方 NuGet 下载较慢，复跑改用 Microsoft 同版 Linux CPU 发行包并校验 SHA-256 | [SDK 摘要](../../../runs/W19/P030/20261230T021622Z-env.6Px37g/runtime.sha256) [CMake 配置](../../../runs/W19/P030/20261230T021637Z-build.FqUBuT/cmake-cache.txt) |
| 官方 `ExampleApp` | 100 次 `Policy::step`，50 Hz。最后输出 29 维关节命令，第一关节 `q=+0.0828 rad`、`kp=40.2`、`kd=2.56` | [官方程序输出](../../../runs/W19/P030/20261230T022715Z-official.2mLscS/stdout.log) |
| 原生 CTest | 119 项登记，117 项通过，2 项按 GPU/TensorRT 后端配置跳过 | [完整测试日志](../../../runs/W19/P030/20261230T022718Z-upstream-test.0eHZvq/stdout.log) |
| 课程断言 | 2 项通过，覆盖独立重跑首关节值一致和缺失检查点拒绝 | [输出](../../../runs/W19/P030/20261230T022723Z-contract.TSvpXe/stdout.log) [结果](../../../runs/W19/P030/20261230T022723Z-contract.TSvpXe/stderr.log) |

源码根许可 Apache-2.0。使用提交内 `fastsac_g1_29dof.onnx` 和 `g1-29dof-loco.yaml`，检查点 SHA-256 `8346fd90778439395922a8c7256f24125ae84b8dea949128bac9e23c02bc7717`。该程序验证原生推理、观察和命令接口。本机未接入机器人、未运行物理仿真。 [源码许可证](https://github.com/amazon-far/holosoma/blob/2d1b39bf761a8c4e9eac9b0594a34da493c41dfd/LICENSE) [ORT 发行页](https://github.com/microsoft/onnxruntime/releases/tag/v1.30.0) [预设、模型和二进制摘要](../../../runs/W19/P030/20261230T022715Z-official.2mLscS/inputs.sha256)

```bash
cd /home/ps/ThirdWorks/allWorks
tools/run-check.sh W19 P030 env 160 -- bash "$PWD/projects/W19/P030/env.sh"
tools/run-check.sh W19 P030 build 480 -- bash "$PWD/projects/W19/P030/build.sh"
tools/run-check.sh W19 P030 official 30 -- unshare --user --map-root-user --net bash "$PWD/projects/W19/P030/run.sh"
tools/run-check.sh W19 P030 upstream-test 180 -- unshare --user --map-root-user --net bash "$PWD/projects/W19/P030/run.sh" --upstream
tools/run-check.sh W19 P030 contract 45 -- unshare --user --map-root-user --net bash "$PWD/projects/W19/P030/run.sh" --contract
```
