# P105 Bullet3 实验

## 方法与通过条件

L0 从球心高度 `1 m` 静止释放半径 `0.05 m` 的球，重力 `9.81 m/s²`，采用 `1/240 s` 步长。接触时把球心投影至不穿透平面的位置，用恢复系数处理法向速度。对照首次接触的解析时间，验证静止高度、反弹和越界参数。 [课程入口](../../labs/P105/README.md)

L1 运行 `PyBullet DIRECT` 的平面、小球及独立滑动关节。通过条件为首次接触时间与 L0 相差小于 30 ms，静止高度和关节目标误差各小于 2 mm，球体法向力距 `9.81 N` 小于 `0.1 N`，越界关节索引抛出 `pybullet.error`。该场景只使用法向接触与单轴位置控制。 [SDK 对照](../../labs/P105/optional_upstream/sdk_demo.py)

官方 Python 样例使用 wheel 中未改写的 `pybullet_examples.jacobian`。它先尝试共享内存，再回退到 DIRECT。运行使用独立 IPC 与网络命名空间，无外部物理服务器，比较 `getLinkState` 的末端质心速度与 `J(q)q̇`。 [运行命令](../../runs/W51/P105/20261230T063233Z-official.CDBWLf/argv.sh) · [公开样例](https://github.com/bulletphysics/bullet3/blob/d3afe76132fc76b0f9b2359cbaef47a3766e7fbb/examples/pybullet/examples/jacobian.py)

原生 C++ 验收覆盖 `Test_Collision_PASS`。整仓构建依赖缺失后，在独立缓存检出 329 个文件，复用同一提交原有的 LinearMath、GoogleTest 与碰撞测试构建文件。L0 把球与平面处理成理想约束，省略了 Bullet 的接触补偿、迭代误差以及摩擦。解析自由落体只在触地前作为对照。 [缓存检出](../../runs/W51/P105/20261230T063610Z-build.BCHtC8/collision-source.json) · [原生构建入口](../../labs/P105/optional_upstream/collision/CMakeLists.txt)

## 从增量目录执行

```bash
cd /media/ps/lanyuebot/ThirdWorks/allWorks/EmbodiedAI_OSS_Expansion_64
bash scripts/run-check.sh P105 offline 30 -- /usr/bin/python3 demo.py
bash scripts/run-check.sh P105 contract 30 -- /usr/bin/python3 -m unittest -v
bash scripts/run-check.sh P105 env 180 -- unshare --user --map-root-user --net --kill-child \
  bash "$PWD/labs/P105/setup.sh"
bash scripts/run-check.sh P105 official 60 -- unshare --user --map-root-user --net --kill-child \
  "$PWD/envs/P105/venv/bin/python" -m optional_upstream.sdk_demo
bash scripts/run-check.sh P105 official 60 -- unshare --user --map-root-user --net --ipc --kill-child \
  "$PWD/envs/P105/venv/bin/python" -m pybullet_examples.jacobian
bash scripts/run-check.sh P105 build 600 -- /usr/bin/python3 \
  "$PWD/labs/P105/optional_upstream/prepare_collision_source.py"
bash scripts/run-check.sh P105 build 600 -- unshare --user --map-root-user --net --kill-child bash -euc '
  revision=$(git -C "$EW_REPO" rev-parse HEAD)
  source="$EW_ROOT/cache/P105/collision-source-$revision"
  build="$EW_ROOT/envs/P105/native-collision/$revision"
  [[ "$(git -C "$source" rev-parse HEAD)" == "$revision" ]]
  cmake -S "$EW_LAB/optional_upstream/collision" -B "$build" \
    -DBULLET_PHYSICS_SOURCE_DIR="$source" -DCMAKE_BUILD_TYPE=Release -DCMAKE_POLICY_VERSION_MINIMUM=3.5
  cmake --build "$build" --parallel 4 --target Test_Collision
'
bash scripts/run-check.sh P105 upstream-test 120 -- unshare --user --map-root-user --net --kill-child bash -euc '
  revision=$(git -C "$EW_REPO" rev-parse HEAD)
  ctest --test-dir "$EW_ROOT/envs/P105/native-collision/$revision" -R "^Test_Collision_PASS$" \
    --no-tests=error --output-on-failure -V --output-junit "$EW_RUN_DIR/ctest.xml"
'
```

前台可用 Ctrl+C 停止。依赖安装使用项目缓存中的校验 wheel。原生测试首次准备时从公开 Git 补齐校验范围内的对象，之后的构建和测试在隔离网络中运行。 [环境与版本](ENV.md)

## 测量

| 阶段 | 实测结果 | 原始证据 |
| --- | --- | --- |
| L0 | 首次接触 `0.441667 s`，静止高度 `0.05 m` | [运行](../../runs/W51/P105/20261230T063219Z-offline.CiYBC1/stdout.log) |
| 课程测试 | 3 项通过，覆盖接触、恢复系数、非法初值和时步 | [测试](../../runs/W51/P105/20261230T063219Z-contract.RbFOK7/stderr.log) |
| PyBullet SDK | 首次接触 `0.445833 s`，静止高度 `0.04999 m`，法向力 `9.81 N`，目标 `0.2 m`，位置误差 `1.11e-16 m`，越界查询被拒绝 | [指标](../../runs/W51/P105/20261230T063233Z-official.FSyjPv/stdout.log) |
| 上游官方例子 | 雅可比速度与 API 反馈的线速度最大分量差值 `2.84e-14 m/s`，角速度分量差值为零，退出 0 | [运行](../../runs/W51/P105/20261230T063233Z-official.CDBWLf/stdout.log) · [退出码](../../runs/W51/P105/20261230T063233Z-official.CDBWLf/exit-code.txt) |
| 整仓 C++ 初次配置 | 160 文件的稀疏工作树缺少 `VERSION`、`src` 和 `test`，配置退出 1。`App_HelloWorld` 未执行 | [配置报错](../../runs/W51/P105/20261230T063219Z-build.H0v3lI/stderr.log) · [检出清单](source_scope.txt) |
| 上游原生碰撞测试 | 补齐固定版本后链接 `Test_Collision`。CTest 1 个目标通过，内部五项 GoogleTest 全通过，覆盖 GJK/MPR、GJK/EPA、解析球间距离和高度场过滤 | [构建](../../runs/W51/P105/20261230T063644Z-build.f0M6JV/stdout.log) · [测试](../../runs/W51/P105/20261230T063709Z-upstream-test.fAD0fF/stdout.log) · [JUnit](../../runs/W51/P105/20261230T063709Z-upstream-test.fAD0fF/ctest.xml) |
