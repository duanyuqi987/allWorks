# P105 Bullet3 关节与接触实验

L0 用标准库构建一个小球与刚性平面的一维模型。接触时将球心约束在半径高度，以恢复系数更新法向速度。测试覆盖首次接触、反弹规律及无效步长、穿透初值与超限恢复系数。

```bash
cd /media/ps/lanyuebot/ThirdWorks/allWorks/EmbodiedAI_OSS_Expansion_64/labs/P105
PYTHONDONTWRITEBYTECODE=1 /usr/bin/python3 demo.py
PYTHONDONTWRITEBYTECODE=1 /usr/bin/python3 -m unittest -v
```

L1 通过 PyBullet `DIRECT` 完成 480 个固定步。小球和平面由几何图元构成，另用独立的滑动关节检查位置控制。下列命令使用项目缓存中的 wheel 安装。需要重新取包时用 `bash setup.sh --fetch`。

```bash
bash setup.sh
env -u PYTHONPATH -u PYTHONHOME PYTHONNOUSERSITE=1 PYTHONDONTWRITEBYTECODE=1 \
  unshare --user --map-root-user --net --kill-child \
  ../../envs/P105/venv/bin/python -m optional_upstream.sdk_demo
```

所有长度、速度和力分别以 m、m/s、N 表示。SDK 断言包含首次接触、静止高度、法向力、目标位置误差和关节越界。执行证据见 [项目实验](../../analysis/P105/EXPERIMENT.md)。
