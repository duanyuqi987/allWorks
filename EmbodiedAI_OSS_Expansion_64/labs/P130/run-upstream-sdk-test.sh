#!/usr/bin/env bash
set -euo pipefail

bundle=$1
python=${P130_SDK_PYTHON:-/home/ps/anaconda3/envs/isaaclab/bin/python}
runtime="$EW_ROOT/envs/P130/sdk2py"
sdk=814556d15970dd2ecf1c9984e845ca02ab07e206
example="$EW_REPO/simulate_python/test/test_unitree_sdk2.py"
test "$(ip -o link show | cut -d: -f2 | tr -d ' ')" = lo
git hash-object -- "$example" > "$EW_RUN_DIR/upstream-test-blob.txt"
[[ $(cat -- "$EW_RUN_DIR/upstream-test-blob.txt") == "$(git -C "$EW_REPO" rev-parse HEAD:simulate_python/test/test_unitree_sdk2.py)" ]]
export PYTHONPATH="$runtime/python:$runtime/unitree_sdk2_python-$sdk" PYTHONUNBUFFERED=1

# 关闭本次启动的接收端和原生无限循环示例。
cleanup() {
    if [[ -n "${client:-}" ]]; then
        kill "$client" 2>/dev/null || true
        wait "$client" 2>/dev/null || true
    fi
    if [[ -n "${peer:-}" ]]; then
        kill "$peer" 2>/dev/null || true
        wait "$peer" 2>/dev/null || true
    fi
}
trap cleanup EXIT

env --default-signal=TERM "$EW_ROOT/envs/P130/bin/bridge-smoke" upstream-go2 "$bundle/unitree_robots/go2/scene.xml" \
    "$EW_RUN_DIR/upstream-dds.json" &
peer=$!
env --default-signal=TERM "$python" -B "$example" \
    > "$EW_RUN_DIR/upstream-example.stdout.log" 2> "$EW_RUN_DIR/upstream-example.stderr.log" &
client=$!
wait "$peer"
peer=
rg -m 1 '^Position:' "$EW_RUN_DIR/upstream-example.stdout.log"
rg -m 1 '^IMU state:' "$EW_RUN_DIR/upstream-example.stdout.log"
kill "$client"
client_exit=0
wait "$client" || client_exit=$?
client=
printf '%s\n' "$client_exit" > "$EW_RUN_DIR/original-example-stop-code.txt"
[[ "$client_exit" == 143 ]]
