# P106 SAPIEN 实测和复跑

测试于 2026-12-30 在本机运行。官方 Python 离屏例程与 wheel 内的同名脚本逐字节一致。上游 CPU 测试与离屏例程来自固定提交的 Git blob。 [源码对象清单](../../runs/W51/P106/20261230T071112Z-build.aVmb8V/source-blobs.json)

| 场景与配置 | 实测与断言 | 证据 |
| --- | --- | --- |
| 原版 `offscreen.py`，Mesa Vulkan | 退出 `0`，生成 128×128 RGB，红色方块占据 2,116 像素。 | [原版图像](../../runs/W51/P106/20261230T071355Z-official.YKXQ2R/sapien_offscreen.png) · [指标](../../runs/W51/P106/20261230T071355Z-official.YKXQ2R/metrics.json) |
| CPU 无视窗滑轨，600 步，时步 1/240 s | 目标 `0.2 m`，打开到 `0.199629 m`，回位 `0.000000 m`。球心静止高度 `0.050000 m`，保持 1 对接触。 | [CPU 指标](../../runs/W51/P106/20261230T071454Z-offline.zTQKAB/metrics.json) |
| 同一场景加 128×96 RGB-D | 打开和关闭时的光轴深度分别为 `2.169629 m` 和 `1.970000 m`。外参反变换得到滑块前表面，内参重投影回原像素，分别用 2 mm 和 1 px 容差检查。 | [RGB-D 指标](../../runs/W51/P106/20261230T071454Z-contract.TMNhJ9/metrics.json) · [打开图](../../runs/W51/P106/20261230T071454Z-contract.TMNhJ9/open-rgb.png) · [关闭图](../../runs/W51/P106/20261230T071454Z-contract.TMNhJ9/closed-rgb.png) |
| 十个行程目标，含 0 m 和 0.3 m 两端 | 十组均通过最大定位误差 2 mm 的断言，实测最大打开误差为 0.471 mm。 | [目标扫描](../../runs/W51/P106/20261230T071454Z-contract.tokcEL/metrics.json) |
| 超出行程的 `0.35 m` 输入 | 参数入口按预期退出 `2`，外层验收退出 `0`，未产生仿真指标。 | [负例日志](../../runs/W51/P106/20261230T071454Z-contract.PpAAkR/negative.log) |
| 原版 CPU `test_system` 和 `test_material` | 6 项通过，覆盖时间步与配置、接触、射线、状态序列化及材质。 | [单测日志](../../runs/W51/P106/20261230T071214Z-upstream-test.2SbCHX/stderr.log) |

首次课程滑轨采用默认摩擦，早期配置在 1 cm 目标上只到约 0.95 mm。驱动诊断记录了默认关节摩擦 `0.05`，最后按标定用的理想滑轨把摩擦显式设为零，并保留本关节的纠偏计算。十组目标已重新实跑。CPU 性能随软件渲染环境变化，标定结果只用于合成场景的坐标一致性。 [初次扫描失败](../../runs/W51/P106/20261230T071355Z-contract.o5Wcfp/stderr.log) · [驱动诊断](../../runs/W51/P106/20261230T071430Z-contract.Cklhbw/stdout.log)

按 [环境页](ENV.md) 完成安装后，从增量根目录执行。

```bash
bash scripts/run-check.sh P106 official 150 -- \
    unshare --user --map-root-user --net --kill-child bash "$PWD/labs/P106/run-offscreen.sh"
bash scripts/run-check.sh P106 offline 90 -- \
    unshare --user --map-root-user --net --kill-child bash -euc '
        unset DISPLAY WAYLAND_DISPLAY
        export CUDA_VISIBLE_DEVICES=""
        "$EW_ROOT/envs/P106/venv/bin/python" "$EW_LAB/simulate-slider.py"
    '
bash scripts/run-check.sh P106 contract 130 -- \
    unshare --user --map-root-user --net --kill-child bash -euc '
        unset DISPLAY WAYLAND_DISPLAY
        export CUDA_VISIBLE_DEVICES="" VK_ICD_FILENAMES=/usr/share/vulkan/icd.d/lvp_icd.x86_64.json
        export LP_NUM_THREADS=4 XDG_CACHE_HOME="$EW_ROOT/cache/P106/xdg-contract"
        "$EW_ROOT/envs/P106/venv/bin/python" "$EW_LAB/simulate-slider.py" --render
    '
bash scripts/run-check.sh P106 upstream-test 120 -- \
    unshare --user --map-root-user --net --kill-child bash -euc '
        unset DISPLAY WAYLAND_DISPLAY
        export CUDA_VISIBLE_DEVICES="" PYTHONPATH="$EW_ROOT/cache/P106/audited-source/unittest"
        "$EW_ROOT/envs/P106/venv/bin/python" -m unittest -v test_physx.test_system test_physx.test_material
    '
```
