# P058 Piper 中文语音复现

在远程 Ubuntu 22.04 主机使用 Piper 1.9.3、ONNX CPU 后端和官方 huayan medium 权重。中文前端依赖 zh extra；联网取 g2pW 需支持宿主配置的 SOCKS，已在项目 venv 补齐。语音生成数据和前端模型缓存保存在工作区。

~~~bash
cd /media/ps/lanyuebot/ThirdWorks/allWorks
bash tools/run-check.sh W33 P058 official 420 -- bash -euc '
  sha=$(git -C "$EW_ROOT/upstream/W33/P058" rev-parse HEAD)
  export XDG_CACHE_HOME="$EW_ROOT/cache/P058" HF_HOME="$EW_ROOT/cache/P058/hf"
  export XDG_DATA_HOME="$EW_ROOT/assets/P058"
  cd "$EW_RUN_DIR"
  "$EW_ROOT/envs/P058/$sha/bin/python" -m piper_tts \
    -m "$EW_ROOT/assets/P058/zh_CN-huayan-medium.onnx" \
    -f "$EW_RUN_DIR/sample.wav" -- "机器人已完成工作站预检，请核对实验结果。"
'
~~~

输出为 22050 Hz、单声道、16 位 PCM，时长 4.296 s，RMS 为 5495。上游音素类型测试 9 项通过。该语音文件在 W48 经 P050 转采样并检测到语音区间。

[官方使用说明](https://github.com/OHF-Voice/piper1-gpl/blob/1b1c60ceee4f1c861f1159aaae03d05050c2999c/docs/CLI.md) · [运行日志](../../../runs/W33/P058/20261229T102400Z-official.Rur4qk/stderr.log) · [WAV 断言](../../../runs/W33/P058/20261229T102622Z-contract.hb8h3z/stdout.log) · [上游测试](../../../runs/W33/P058/20261229T102622Z-upstream-test.XEBqMo/stdout.log)
