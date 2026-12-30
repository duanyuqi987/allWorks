# P107 ManiSkill 环境

项目私有 `envs/P107/venv` 使用只读 `point2pose` 底座的 Python `3.11.16`、PyTorch `2.7.0+cu128` 和 NumPy `2.1.3`，安装 SAPIEN `3.0.3` 官方 wheel 与 Gymnasium `1.2.3`。SAPIEN wheel 沿用 P106 的发行文件与已核对的 SHA-256，安装目标为 P107。 [P106 环境](../P106/ENV.md) · [实际依赖](../../runs/W51/P107/20261230T072241Z-env.NcBe4B/stdout.log)

ManiSkill `3.0.1` 官方 wheel 为 101,729,066 字节，SHA-256 `685de2f03c300b1ede49881a1bf6306ad062082d39c8d3be8b8e85603f32e33a`，官方 Git 发布标签 `v3.0.1` 对应 `a4a4f9272ad64b1564035874b605ceb687b63ed8`。实际任务调用固定分支源码 `62ff3a5`。wheel 的 498 项资源与该 Git 树匹配，含 PickCube 所用的 21 项必要素材。 [PyPI 文件](https://pypi.org/project/mani-skill/3.0.1/#files) · [版本标签](https://github.com/mani-skill/ManiSkill/tree/v3.0.1) · [发布校验](../../runs/W51/P107/20261230T071753Z-env.ZUUY8l/assets.sha256) · [素材 Git 对象](../../runs/W51/P107/20261230T072301Z-build.ere9l3/assets-bounds.json)

物理后端固定 PhysX CPU。纯状态案例禁用渲染。RGB-D 复用 P106 的 Mesa llvmpipe 离屏路径。SAPIEN 的通用 `cpu` 设备别名无法创建当前软件 Vulkan 渲染系统，而其原生完整 PCI 名称有效。固定提交会按冒号切分该名称，为 RGB-D 和对应测试增加了进程内设备参数适配。 [设备探针](../../runs/W51/P107/20261230T072350Z-env.XS30S7/stdout.log) · [局部适配](../../labs/P107/software_backend.py)

按顺序准备私有环境。首次运行前先完成 [P106 的 wheel 准备](../P106/ENV.md)。

```bash
cd /media/ps/lanyuebot/ThirdWorks/allWorks/EmbodiedAI_OSS_Expansion_64
/home/ps/anaconda3/envs/point2pose/bin/python -m venv --system-site-packages envs/P107/venv
PIP_CACHE_DIR="$PWD/cache/P107/pip" envs/P107/venv/bin/python -m pip install --only-binary=:all: \
    -r labs/P107/requirements.lock
bash scripts/run-check.sh P107 env 1000 -- /usr/bin/python3 "$PWD/../tools/fetch-public-ranges.py" --workers 12 \
    'https://files.pythonhosted.org/packages/4a/44/cac08a55040c45f31e18cdc09a9dcc74bbd053fa36eb78c527d0318862bb/mani_skill-3.0.1-py3-none-any.whl' \
    mani_skill-3.0.1-py3-none-any.whl 101729066 685de2f03c300b1ede49881a1bf6306ad062082d39c8d3be8b8e85603f32e33a
envs/P107/venv/bin/python -m pip install --no-index --no-deps \
    assets/P106/sapien-3.0.3-cp311-cp311-manylinux_2_28_x86_64.whl assets/P107/mani_skill-3.0.1-py3-none-any.whl
bash scripts/run-check.sh P107 build 600 -- /usr/bin/python3 "$PWD/labs/P107/prepare-source.py"
bash scripts/run-check.sh P107 build 135 -- bash -euc '"$EW_ROOT/envs/P107/venv/bin/python" "$EW_LAB/stage-assets.py"'
```

规划示范补充验证使用独立目录 `envs/P107/planner-numpy1`。MPLib `0.1.1` 配 NumPy `2.1.3` 时在原生 `ArticulatedModel` 初始化段错误，使用 `1.26.4` 覆盖层后复跑通过。主课的 NumPy `2.1.3` 用于随机步进与原版测试。 [故障堆栈](../../runs/W51/P107/20261230T072627Z-official.KTeX4a/stderr.log) · [上游类似问题](https://github.com/mani-skill/ManiSkill/issues/1100) · [私有覆盖层探针](../../runs/W51/P107/20261230T072850Z-env.MnUyPX/stdout.log)

```bash
bash scripts/run-check.sh P107 env 600 -- /usr/bin/python3 "$PWD/../tools/fetch-public-ranges.py" --workers 8 \
    'https://files.pythonhosted.org/packages/3a/d0/edc009c27b406c4f9cbc79274d6e46d634d139075492ad055e3d68445925/numpy-1.26.4-cp311-cp311-manylinux_2_17_x86_64.manylinux2014_x86_64.whl' \
    numpy-1.26.4-cp311-cp311-manylinux_2_17_x86_64.manylinux2014_x86_64.whl \
    18252005 666dbfb6ec68962c033a450943ded891bed2d54e6755e35e5835d63f4f6931d5
envs/P107/venv/bin/python -m pip install --no-index --no-deps --target envs/P107/planner-numpy1 \
    assets/P107/numpy-1.26.4-cp311-cp311-manylinux_2_17_x86_64.manylinux2014_x86_64.whl
```
