# P025 GMR 官方 BVH 到 Unitree G1

本机 Ubuntu 22.04.5，使用独立 Python 3.10、PyTorch 2.3.1+cpu、Mink 1.3.0、MuJoCo 3.13.0。IK 版本来自上游锁文件，SMPL-X 依赖固定到其中的提交。CPU 学习环境另锁 NumPy 1.26.4 和 OpenCV 4.10.0.84。原脚本的转换和落盘路径照常执行，预览替换为只记录关节的接收器。运行不含 SMPL-X 人体模型。上游代码 MIT，LAFAN1 原始 BVH 根据其 CC BY-NC-ND 4.0 许可在本地非商业研究用，样本及其转换轨迹保留在本机。[上游案例](https://github.com/YanjieZe/GMR/blob/25f56db79ac411258b377b6d4ccba0c8ff3372ac/README.md#L344) · [Ubisoft 数据源及许可证](https://github.com/ubisoft/ubisoft-laforge-animation-dataset/tree/94084601bacdf9cc3764b5c73daaeccae6035fac)

```bash
cd /media/ps/lanyuebot/ThirdWorks/allWorks
bash tools/run-check.sh W17 P025 env 700 -- bash "$PWD/projects/W17/P025/env.sh"
bash tools/run-check.sh W17 P025 fetch 300 -- /usr/bin/python3 "$PWD/projects/W17/P025/fetch_bvh.py"
bash tools/run-check.sh W17 P025 official 120 -- unshare --user --map-root-user --net --kill-child bash "$PWD/projects/W17/P025/run.sh"
bash tools/run-check.sh W17 P025 upstream-test 150 -- unshare --user --map-root-user --net --kill-child bash "$PWD/projects/W17/P025/run.sh" --upstream
bash tools/run-check.sh W17 P025 contract 90 -- unshare --user --map-root-user --net --kill-child bash "$PWD/projects/W17/P025/run.sh" --contract
```

原始 ZIP 用范围请求获取 `walk1_subject1.bvh`，ZIP 成员 CRC 由标准库检查，并保留 BVH 的 SHA-256。官方入口完成 7840 帧，30 Hz，输出 36 维广义位置和 29 维关节。平面根轨迹路径长 156.2515 m，基座高度 0.6501–0.8306 m，最大关节边界超限约 5.55×10⁻¹⁷ rad。上游 7 项、课程 2 项通过。两次完整回放的 NumPy 轨迹字节相等。这里检验的是运动学重定向，接触力、机器人动力平衡及步态可执行性需独立仿真。

[环境冻结](../../../runs/W17/P025/20261230T014747Z-env.LsIcdD/pip-freeze.txt) · [原样本出处与摘要](../../../runs/W17/P025/20261230T014814Z-fetch.bBK2iR/input.json) · [官方结果](../../../runs/W17/P025/20261230T014917Z-official.22wlm3/metrics.json) · [完整复跑](../../../runs/W17/P025/20261230T015013Z-official.A6DYd9/metrics.json) · [上游测试](../../../runs/W17/P025/20261230T014939Z-upstream-test.PEOzor/stdout.log) · [课程测试](../../../runs/W17/P025/20261230T014945Z-contract.4VDcFX/stderr.log)
