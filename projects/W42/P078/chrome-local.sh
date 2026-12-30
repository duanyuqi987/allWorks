#!/usr/bin/env bash
# 将 Chromium 子进程日志保存在当前运行目录。
set -euo pipefail
exec >> "$EW_RUN_DIR/chrome.log" 2>&1
exec "$EW_STAGEHAND_CHROME_BIN" "$@"
