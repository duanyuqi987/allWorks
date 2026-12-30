#!/usr/bin/env bash
set -euo pipefail
if [[ ${1:-} != --inside ]]; then
    exec unshare --user --map-root-user --net bash "$0" --inside "$@"
fi
shift
ip link set lo up
envdir="$EW_ROOT/envs/P064/2679150eefca398121e6d8685977dd139aee73b0"
script="$EW_ROOT/projects/W36/P064/replay.py"
export PATH="$EW_ROOT/envs/P064/build-tools/bin:$PATH" UV_CACHE_DIR="$EW_ROOT/cache/uv" UV_OFFLINE=1
export REACHY_MINI_INSTANCE_PATH="$EW_RUN_DIR/instance" XDG_CONFIG_HOME="$EW_RUN_DIR/config"
export XDG_CACHE_HOME="$EW_RUN_DIR/cache" HF_HOME="$EW_RUN_DIR/hf" HF_HUB_OFFLINE=1
export REACHY_MINI_SKIP_DOTENV=1 HF_REALTIME_CONNECTION_MODE=local
export HF_REALTIME_WS_URL=ws://127.0.0.1:8765/v1/realtime
export OMP_NUM_THREADS=3
unset OPENAI_API_KEY HF_TOKEN HUGGING_FACE_HUB_TOKEN
unset HTTP_PROXY HTTPS_PROXY ALL_PROXY http_proxy https_proxy all_proxy
if [[ ${1:-} == --upstream ]]; then
    cd "$envdir/source"
    unset REACHY_MINI_MEMORY_ENABLED LOCAL_VAD_ENABLED LOCAL_BARGE_IN_ENABLED
    export GIT_DIR="$EW_REPO/.git" GIT_WORK_TREE="$envdir/source"
    exec "$envdir/bin/python" -m pytest -q -ra -p no:cacheprovider tests
fi
export REACHY_MINI_APP_TIMEOUT_MINUTES=0 REACHY_MINI_MEMORY_ENABLED=false
export LOCAL_VAD_ENABLED=false GESTURES_ENABLED=false
"$envdir/bin/reachy-mini-daemon" --sim --headless --no-media --no-wake-up-on-start > "$EW_RUN_DIR/daemon.log" 2>&1 &
daemon=$!
"$envdir/bin/python" "$script" --backend > "$EW_RUN_DIR/backend.log" 2>&1 &
backend=$!
trap 'kill "$daemon" "$backend" ${app:-} 2>/dev/null || true; wait 2>/dev/null || true' EXIT
ready=0
for attempt in {1..30}; do
    if curl --disable --silent --fail http://127.0.0.1:8000/api/daemon/status > "$EW_RUN_DIR/daemon-status.json"; then
        ready=1
        break
    fi
    kill -0 "$daemon" || exit 1
    sleep 0.4
done
[[ $ready == 1 ]]
"$envdir/bin/python" "$script" --app > "$EW_RUN_DIR/app.log" 2>&1 &
app=$!
"$envdir/bin/python" "$script" "$@"
