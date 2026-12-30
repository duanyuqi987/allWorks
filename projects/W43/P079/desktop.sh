#!/usr/bin/env bash
set -euo pipefail
umask 077
phase=$1
server="$EW_ROOT/envs/P079/desktop/usr/bin/Xvfb"
service="$EW_ROOT/assets/P079/cli-0.36.11/cua-spacesd-linux-x86_64"
if [[ "$phase" == official ]]; then
    service="$EW_ROOT/assets/P079/spacesd-0.27.10-linux/cua-spacesd"
fi
python="$EW_ROOT/envs/P079/release-0.36.11/bin/python"
mkdir -p "$EW_RUN_DIR/xdg/runtime" "$EW_RUN_DIR/cua-state/spacesd"
export DISPLAY=:99 XDG_RUNTIME_DIR="$EW_RUN_DIR/xdg/runtime"
chmod 700 "$XDG_RUNTIME_DIR"
"$server" "$DISPLAY" -screen 0 640x480x24 -nolisten tcp > "$EW_RUN_DIR/xvfb.log" 2>&1 &
xvfb_pid=$!
fixture_pid=
service_pid=
trap 'rm -f "$EW_RUN_DIR/local-token"; kill ${service_pid:-} ${fixture_pid:-} "$xvfb_pid" 2>/dev/null || true; wait 2>/dev/null || true' EXIT
for (( i=0; i<50; ++i )); do
    if xset q > /dev/null 2>&1; then break; fi
    kill -0 "$xvfb_pid"
    sleep 0.1
done
xset q > /dev/null
xsetroot -solid '#123724'
xmessage -geometry 330x140+120+90 -file "$EW_ROOT/assets/P079/desktop.txt" > "$EW_RUN_DIR/xmessage.log" 2>&1 &
fixture_pid=$!
kill -0 "$fixture_pid"
"$python" -c 'import secrets; print(secrets.token_hex(24))' > "$EW_RUN_DIR/local-token"
"$service" serve --listen 127.0.0.1:3211 --quic-port 0 --no-mcp \
    --token-file "$EW_RUN_DIR/local-token" --data-dir "$EW_RUN_DIR/cua-state/spacesd" \
    --downloads-dir "$EW_RUN_DIR/tmp" > "$EW_RUN_DIR/spacesd.log" 2>&1 &
service_pid=$!
for (( i=0; i<60; ++i )); do
    if ss -H -ltn 'sport = :3211' | grep -q '127\.0\.0\.1:3211'; then break; fi
    kill -0 "$service_pid"
    sleep 0.1
done
ss -H -ltn 'sport = :3211'
"$python" "$EW_ROOT/projects/W43/P079/local_case.py" "$phase"
