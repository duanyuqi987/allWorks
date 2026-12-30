# P062 Pipecat 源码学习记录

固定提交 `7d96b511273d93a84ba1a1c762a89ea3a70477e1`。P062 课程在 CPU 上运行官方心跳样例及内存帧管线。

1. Pipeline 把来源、处理器和下游组成有序的处理链。StartFrame 建立各处理器的工作状态，数据帧按照 FrameDirection 送往下一节点。[管线装配](https://github.com/pipecat-ai/pipecat/blob/7d96b511273d93a84ba1a1c762a89ea3a70477e1/src/pipecat/pipeline/pipeline.py#L91)
2. PipelineWorker 发心跳帧并从下游观察返回。处理器停滞时，监视任务超时并触发应用的回调。[心跳与超时](https://github.com/pipecat-ai/pipecat/blob/7d96b511273d93a84ba1a1c762a89ea3a70477e1/src/pipecat/pipeline/worker.py#L1770)
3. FrameFilter 只保留指定类型，系统帧和结束帧依旧可通过。上游测试工具默认从返回观察中移除自动注入的 EndFrame，本实验显式送入结束帧以检查它穿透过滤器。[过滤逻辑](https://github.com/pipecat-ai/pipecat/blob/7d96b511273d93a84ba1a1c762a89ea3a70477e1/src/pipecat/processors/filters/frame_filter.py#L30) · [上游测试工具](https://github.com/pipecat-ai/pipecat/blob/7d96b511273d93a84ba1a1c762a89ea3a70477e1/src/pipecat/tests/utils.py#L242)
