# P056 官方案例复现

当前 llama.cpp 在 CPU 运行官方 Qwen3.5-0.8B Q4_0，输出 workcell-ready.。采样及语法解析上游测试 2 项通过。

按官方 README 的 Qwen 示例，固定模型 revision、CPU、上下文和温度，采用一次单轮文本生成。构建该版本 CLI 必须开启 LLAMA_BUILD_SERVER 构建选项；本次只是本地 CLI 运行。

[官方运行命令](../../../runs/W32/P056/20261229T102212Z-official.IUsNm2/argv.sh) · [案例输出](../../../runs/W32/P056/20261229T102212Z-official.IUsNm2/stdout.log) · [课程测试命令](../../../runs/W32/P056/20261229T102245Z-contract.GuR5UJ/argv.sh) · [部署证据](../../../runs/W32/P056/20261229T101537Z-build.ULH3y0/stdout.log) · [上游测试](../../../runs/W32/P056/20261229T102212Z-upstream-test.vxiYkU/stdout.log)
