#!/usr/bin/env bash
set -euo pipefail
# 在虚拟显示器中启动官方 EdgeTX SDL 模拟界面。
ip link set lo up
mount -t tmpfs -o size=96m tmpfs /tmp
unset XAUTHORITY WAYLAND_DISPLAY
rev=$(git -C "$EW_REPO" rev-parse HEAD)
build="$EW_ROOT/envs/P008/$rev/build"
x11="$EW_ROOT/envs/P010/v5.0.8"
export SDL_VIDEODRIVER=x11 SDL_AUDIODRIVER=dummy LIBGL_ALWAYS_SOFTWARE=1
cd "$EW_RUN_DIR"
mkdir -p storage settings
sha256sum "$build/simu" > inputs.sha256
"$x11/usr/bin/Xvfb" -displayfd 3 -screen 0 1280x960x24 -nolisten tcp -ac 3>display.txt >xvfb.log 2>&1 &
xvfb=$!
simulator=""
# 停止当前运行自己的 SDL 进程和 X 服务。
cleanup() {
    if [[ -n "$simulator" ]]; then kill -KILL "$simulator" 2>/dev/null || true; fi
    kill "$xvfb" 2>/dev/null || true
    wait || true
}
trap cleanup EXIT
for _ in {1..25}; do
    if [[ -s display.txt ]]; then break; fi
    sleep .2
done
export DISPLAY=":$(<display.txt)"
xdpyinfo >/dev/null
bwrap --unshare-user --uid 1000 --gid 1000 --ro-bind / / --dev /dev --proc /proc --unshare-pid \
    --bind "$EW_RUN_DIR" "$EW_RUN_DIR" "$build/simu" --storage "$PWD/storage" --settings "$PWD/settings" > simu.log 2>&1 &
simulator=$!
for _ in {1..28}; do
    if env LD_LIBRARY_PATH="$x11/usr/lib/x86_64-linux-gnu" "$x11/usr/bin/xdotool" \
        search --onlyvisible --name "EdgeTx Simu" getwindowname %@ >windows.txt; then break; fi
    kill -0 "$simulator"
    sleep .25
done
rg -i 'edgetx simu' windows.txt
xwd -root -silent -out simulator-window.xwd
