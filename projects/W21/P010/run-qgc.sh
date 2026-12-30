#!/usr/bin/env bash
set -euo pipefail
# 执行官方 AppImage 启动自检，或连接隔离空间中的 ArduCopter。
ip link set lo up
mount -t tmpfs -o size=96m tmpfs /tmp
cd "$EW_RUN_DIR"
root="$EW_ROOT/envs/P010/v5.0.8"
mkdir -p config cache data runtime home
chmod 700 runtime
export XDG_CONFIG_HOME="$PWD/config" XDG_CACHE_HOME="$PWD/cache" XDG_DATA_HOME="$PWD/data"
export XDG_RUNTIME_DIR="$PWD/runtime" HOME="$PWD/home"
export LIBGL_ALWAYS_SOFTWARE=1 QT_X11_NO_MITSHM=1 QT_QPA_PLATFORM=xcb QT_QUICK_BACKEND=software
export LANG=en_US.UTF-8 LC_ALL=C.UTF-8 LANGUAGE=en_US
unset DBUS_SESSION_BUS_ADDRESS LD_LIBRARY_PATH WAYLAND_DISPLAY XAUTHORITY QT_QPA_PLATFORMTHEME
"$root/usr/bin/Xvfb" -displayfd 3 -screen 0 1280x960x24 -nolisten tcp -ac 3>display.txt >xvfb.log 2>&1 &
xvfb=$!
app=""
sitl=""
# 只清理由本脚本启动的进程。
cleanup() {
    for pid in "$app" "$sitl" "$xvfb"; do
        if [[ -n "$pid" ]]; then kill "$pid" 2>/dev/null || true; fi
    done
    wait || true
}
trap cleanup EXIT
for _ in {1..25}; do
    if [[ -s display.txt ]]; then break; fi
    sleep .2
done
export DISPLAY=":$(<display.txt)"
xdpyinfo > display-info.txt
# AppImage 在子用户空间中以普通用户运行，移除物理串口可见性。
sandbox=(bwrap --unshare-user --uid 1000 --gid 1000 --ro-bind / / --dev /dev \
    --proc /proc --unshare-pid --unshare-ipc --bind /tmp /tmp --bind "$EW_RUN_DIR" "$EW_RUN_DIR")
if [[ "${1:-}" == --simple-boot-test ]]; then
    if [[ "${EW_TRACE_QGC:-0}" == 1 ]]; then
        "${sandbox[@]}" /usr/bin/strace -f -s 80 -tt -o "$EW_RUN_DIR/trace.log" "$root/squashfs-root/AppRun" --simple-boot-test
        exit
    fi
    "${sandbox[@]}" "$root/squashfs-root/AppRun" --simple-boot-test
    exit
fi
log_categories="qgc.vehicle.multivehiclemanager,qgc.comms.udplink,qgc.vehicle.vehiclelinkmanager,qgc.audio.audiooutput"
export QT_LOGGING_RULES="qgc.vehicle.multivehiclemanager.debug=true;qgc.comms.udplink.debug=true;qgc.vehicle.vehiclelinkmanager.debug=true;qgc.audio.audiooutput.debug=true"
"${sandbox[@]}" "$root/squashfs-root/AppRun" --clear-settings "--logging:$log_categories" > qgc.log 2>&1 &
app=$!
if [[ "${1:-}" == --inspect-startup ]]; then
    sleep 7
    env LD_LIBRARY_PATH="$root/usr/lib/x86_64-linux-gnu" "$root/usr/bin/xdotool" \
        search --onlyvisible --name . getwindowname %@ > windows.txt
    if [[ "$QT_QPA_PLATFORM" == xcb ]]; then xwd -root -silent -out qgc-window.xwd; fi
    exit
fi
repo="$EW_ROOT/cache/P002/$(git -C "$EW_ROOT/upstream/W22/P002" rev-parse HEAD)"
param="$repo/Tools/autotest/default_params/copter.parm"
sha256sum "$EW_ROOT/assets/P010/QGroundControl-x86_64.AppImage" "$param" > inputs.sha256
"$repo/build/sitl/bin/arducopter" --model quad --home "0,0,30,0" \
    --defaults "$param" --serial0 udpclient:127.0.0.1:14550 > sitl.log 2>&1 &
sitl=$!
for _ in {1..240}; do
    if rg -q 'Adding new vehicle link' qgc.log; then break; fi
    if ! kill -0 "$app" "$sitl"; then tail -30 qgc.log; exit 1; fi
    sleep .25
done
rg 'Adding new vehicle link' qgc.log
if [[ "${1:-}" == --disconnect ]]; then
    for _ in {1..20}; do
        if rg -q '::_setActiveVehiclePhase2' qgc.log; then break; fi
        sleep .25
    done
    rg '::_setActiveVehiclePhase2' qgc.log
    kill "$sitl"
    wait "$sitl" || true
    sitl=""
    sleep 9
    /usr/bin/python3 - <<'PYTHON'
from os import environ
from PIL import ImageGrab

image = ImageGrab.grab(xdisplay=environ["DISPLAY"])
image.save("qgc-disconnect.png")
image.crop((0, 0, 960, 180)).resize((1920, 360)).save("qgc-toolbar.png")
PYTHON
    tesseract qgc-toolbar.png stdout --psm 11 -l eng > qgc-toolbar.txt 2> tesseract.log
    rg -i '\b(comms lost|disconnect)\b' qgc-toolbar.txt
fi
if [[ "$QT_QPA_PLATFORM" == xcb ]]; then xwd -root -silent -out qgc-window.xwd; fi
