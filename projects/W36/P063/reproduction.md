# W36 P063 Hugging Face speech-to-speech 复现

Ubuntu 22.04.5、Python 3.12.13、PyTorch 与 torchaudio 2.8.0+cpu。官方 `speech-to-speech serve` 使用系统实际可用的 CPU，串联 Silero、Faster Whisper tiny.en INT8、本机 llama.cpp 上的 Qwen3.5-0.8B Q4_0 和 Kokoro-82M。输入来自本地合成，WebSocket 和 LLM HTTP 只在同一个回环命名空间内通信。 [官方服务模式](https://github.com/huggingface/speech-to-speech/blob/b36689b4ca0001ddd77228e2247d77a47800eed3/README.md#L96) [官方 llama.cpp 适配](https://github.com/huggingface/speech-to-speech/blob/b36689b4ca0001ddd77228e2247d77a47800eed3/README.md#L476)

| 阶段 | 实测结果 | 证据 |
| --- | --- | --- |
| 环境部署 | 固定版本 CPU torch 与同版 torchaudio 可导入。大轮包按 PyPI 字节区间下载，再对照发行 SHA-256。仅部署支持当前 CPU 后端的依赖，关闭额外 Smart Turn 模型 | [环境版本](../../../runs/W36/P063/20261230T025407Z-env.YqGzFz/pip-freeze.txt) [轮包校验](../../../runs/W36/P063/20261230T025403Z-fetch.AehHpB/wheels.json) |
| 官方合成语音往返 | 实际转写 `The work cell is ready.`。模型响应完成，服务端记录 351 输入与 7 输出 token。客户端收回 24 kHz 单声道 45000 个样本，语音 1.875 s。服务端记录本轮端到端 1.78 s | [指标](../../../runs/W36/P063/20261230T025233Z-official.KNmQR5/metrics.json) [服务日志](../../../runs/W36/P063/20261230T025233Z-official.KNmQR5/server.log) [回复音频](../../../runs/W36/P063/20261230T025233Z-official.KNmQR5/reply.wav) |
| 上游测试 | 分段 PCM、Faster Whisper 语言报告、VAD、输入输出重采样、WebSocket 及 Realtime 协议七组共 203 项通过，12.53 s。语言识别轮包安装后全组复跑通过 | [上游测试日志](../../../runs/W36/P063/20261230T025415Z-upstream-test.9sZ0F5/stdout.log) |
| 课程自动化 | 不存在的会话条目返回标准错误后，同连接继续上传合成问句。Whisper 转写 `What is 2 plus 3?`。真实语音回复 `Sure, 2 plus 3 is 5.`，24 kHz 54000 样本、2.25 s。回复 PCM 和输入逐字节不同 | [负例与真实对话](../../../runs/W36/P063/20261230T025345Z-contract.oM5kN5/metrics.json) [回复音频](../../../runs/W36/P063/20261230T025345Z-contract.oM5kN5/reply.wav) |

首轮确认 Realtime 请求需协商 24 kHz PCM。模型回应时 NLTK 会检查本地词法数据的权限，本机默认组写权限使模型回复失败。仅修正该项目的数据子目录权限，并复用固定 NLTK 修订。两个条件分别留有失败日志和成功复验。 [采样率失败](../../../runs/W36/P063/20261230T025057Z-official.dwYAl7/stderr.log) [词法目录权限失败](../../../runs/W36/P063/20261230T025144Z-official.tc1sdS/stderr.log)

公开模型与现有 P053、P056、P059 资产经摘要验证后在本机使用。Silero 固定提交 `7e30209a3e901f9842f81b225f3e93d8199902b1`，Kokoro 权重固定提交 `f3ff3571791e39611d31c381e3a41a3af07b4987`。两段音频均由程序合成。回复音频 SHA-256 分别为 `231e9f8c661613cb581f8a9a267ffb83a8c7827a9c40c5240dc82c3a5e61e7c3` 与 `cb5cf63c08beb0ae4a94df2275eae9b6702680c42774be140fc900f7827c9e74`。 [模型输入摘要](../../../runs/W36/P063/20261230T025226Z-fetch.E4PEbP/inputs.sha256) [Whisper 许可](https://huggingface.co/Systran/faster-whisper-tiny.en) [Kokoro 许可](https://huggingface.co/hexgrad/Kokoro-82M/tree/f3ff3571791e39611d31c381e3a41a3af07b4987)

```bash
cd /home/ps/ThirdWorks/allWorks
tools/run-check.sh W36 P063 fetch 220 -- bash "$PWD/projects/W36/P063/fetch-assets.sh"
tools/run-check.sh W36 P063 fetch 320 -- /home/ps/anaconda3/envs/lanyue-vla-dev/bin/python "$PWD/projects/W36/P063/fetch-wheels.py"
tools/run-check.sh W36 P063 env 150 -- bash "$PWD/projects/W36/P063/env.sh"
tools/run-check.sh W36 P063 official 120 -- bash "$PWD/projects/W36/P063/run.sh"
tools/run-check.sh W36 P063 upstream-test 100 -- bash "$PWD/projects/W36/P063/run.sh" --upstream
tools/run-check.sh W36 P063 offline 60 -- unshare --user --map-root-user --net bash -c '
  export HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 HF_HOME="$EW_ROOT/cache/P063/hf"
  exec "$EW_ROOT/envs/P063/b36689b4ca0001ddd77228e2247d77a47800eed3/bin/python" "$EW_ROOT/projects/W36/P063/synthesize-input.py"
'
tools/run-check.sh W36 P063 contract 100 -- bash "$PWD/projects/W36/P063/run.sh" --contract
```
