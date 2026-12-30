#!/usr/bin/env bash
set -euo pipefail

phase=$1
commit=1eb6642e3f3fdfb7fb13a9794fd6a2dd93ea0e7d
bundle="$EW_ROOT/assets/P130/$commit"
python=${P130_MUJOCO_PYTHON:-$EW_ROOT/envs/P096/venv312/bin/python}
[[ $(git -C "$EW_REPO" rev-parse HEAD) == "$commit" ]]
host_net=$(readlink /proc/self/ns/net)

# 在无网卡和默认路由的独立命名空间内执行每个仿真阶段。
isolated() {
    exec unshare --user --map-root-user --net --kill-child \
        bash "$EW_LAB/inside-loopback.sh" "$host_net" "$@"
}

case "$phase" in
    env)
        isolated "$python" -B -c 'import importlib.metadata as m; import mujoco, platform, numpy
assert mujoco.__version__ == "4.2.0"
print({"python": platform.python_version(), "mujoco": mujoco.__version__, "numpy": numpy.__version__})'
        ;;
    official)
        isolated "$python" -B "$EW_LAB/scene_smoke.py" --bundle "$bundle" \
            --config "$EW_REPO/simulate_python/config.py" --output "$EW_RUN_DIR/metrics.json"
        ;;
    offline)
        isolated "$python" -B -m unittest -v test_sensor_layout
        ;;
    contract)
        isolated bash -e -c '
            "$1" go2 "$2/unitree_robots/go2/scene.xml" "$EW_RUN_DIR/go2-dds.json"
            "$1" g1 "$2/unitree_robots/g1/scene.xml" "$EW_RUN_DIR/g1-dds.json"
        ' bash "$EW_ROOT/envs/P130/bin/bridge-smoke" "$bundle"
        ;;
    upstream-test)
        isolated bash "$EW_LAB/run-upstream-sdk-test.sh" "$bundle"
        ;;
    *) exit 2 ;;
esac
