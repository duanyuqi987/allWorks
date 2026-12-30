# P060 Fish Speech 环境和复现

Ubuntu 22.04、Python 3.10、PyTorch 2.8 CPU，使用固定源代码和公开 S2 Pro codec 权重。SHA-256 为 `74fc41c5a7151c6f350af8bd7e5d6e3accfcc7f3dfbfac23afd35af07052bb2f`。首次安装缺少 `portaudio.h`，从 Ubuntu 包解出开发文件到项目缓存后重装成功。

官方 `fish_speech.models.dac.inference` 接收 [P058 本机合成语音](../../W33/P058/reproduction.md) 的 WAV，输出单声道 44100 Hz、190464 个样本（4.319 秒），整数码流形状 `[10, 93]`。第二次运行同时从音频和索引入口分别解码，两个 PCM 逐样本相同。上游分块和可视化测试 12 项通过。本案范围为 codec，中间文本模型和完整 TTS 服务另有独立入口。

```bash
bash projects/W34/P060/verify.sh official
bash projects/W34/P060/verify.sh upstream-test
bash projects/W34/P060/verify.sh contract
```

## 本次验收证据

| 阶段 | 命令 | 输出 | 退出码 |
| --- | --- | --- | --- |
| 环境 | [命令](../../../runs/W34/P060/20261230T022605Z-env.OXoHjw/argv.sh) | [输出](../../../runs/W34/P060/20261230T022605Z-env.OXoHjw/python.txt) | [退出码](../../../runs/W34/P060/20261230T022605Z-env.OXoHjw/exit-code.txt) |
| 官方案例 | [命令](../../../runs/W34/P060/20261230T023256Z-official.CoKfC5/argv.sh) | [输出](../../../runs/W34/P060/20261230T023256Z-official.CoKfC5/metrics.json) | [退出码](../../../runs/W34/P060/20261230T023256Z-official.CoKfC5/exit-code.txt) |
| 上游测试 | [命令](../../../runs/W34/P060/20261230T023355Z-upstream-test.ncNf07/argv.sh) | [输出](../../../runs/W34/P060/20261230T023355Z-upstream-test.ncNf07/stdout.log) | [退出码](../../../runs/W34/P060/20261230T023355Z-upstream-test.ncNf07/exit-code.txt) |
| 课程断言 | [命令](../../../runs/W34/P060/20261230T023334Z-contract.QqN4tF/argv.sh) | [输出](../../../runs/W34/P060/20261230T023334Z-contract.QqN4tF/metrics.json) | [退出码](../../../runs/W34/P060/20261230T023334Z-contract.QqN4tF/exit-code.txt) |
