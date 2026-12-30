#!/usr/bin/env bash
set -euo pipefail
# 解包核验过的官方 AppImage 和用户态 Xvfb，每个环境文件留在课程工作区。
app_root="$EW_ROOT/envs/P010/v5.0.8"
asset_root="$EW_ROOT/assets/P010"
mkdir -p "$app_root" "$asset_root"
cd "$asset_root"
app=QGroundControl-x86_64.AppImage
digest=06969c67ef58ea063def0a8271447a1cc385438c4a7df36813315b4475146737
if [[ ! -f "$app" ]]; then
    curl --fail --location --retry 2 --max-time 190 -o "$app.part" \
        "https://github.com/mavlink/qgroundcontrol/releases/download/v5.0.8/$app"
    printf '%s  %s\n' "$digest" "$app.part" | sha256sum -c -
    mv -- "$app.part" "$app"
fi
printf '%s  %s\n' "$digest" "$app" | sha256sum -c -
printf '%s  %s\n' "$digest" "$app" > "$EW_RUN_DIR/inputs.sha256"
chmod u+x "$app"
cd "$app_root"
if [[ ! -x squashfs-root/AppRun ]]; then
    "$asset_root/$app" --appimage-extract > "$EW_RUN_DIR/appimage-files.txt"
fi
mkdir -p "$asset_root/debs"
cd "$asset_root/debs"
if [[ ! -x "$app_root/usr/bin/Xvfb" || ! -x "$app_root/usr/bin/xdotool" ]]; then
    /usr/bin/python3 "$EW_ROOT/projects/W23/P004/deb-root.py" "$app_root" "$asset_root/debs" \
        xvfb xdotool libxdo3 xserver-common
    for pkg in ./*.deb; do dpkg-deb -x "$pkg" "$app_root"; done
fi
sha256sum ./*.deb >> "$EW_RUN_DIR/inputs.sha256"
env LD_LIBRARY_PATH="$app_root/usr/lib/x86_64-linux-gnu" ldd "$app_root/usr/bin/Xvfb"
env LD_LIBRARY_PATH="$app_root/usr/lib/x86_64-linux-gnu" ldd "$app_root/usr/bin/xdotool"
