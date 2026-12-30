#!/usr/bin/env bash
set -euo pipefail

project=$(cd -- "$(dirname -- "$0")" && pwd -P)
root=$(cd -- "$project/../../.." && pwd -P)
repo="$root/upstream/W44/P090"
bin="$root/envs/P090/$(git -C "$repo" rev-parse HEAD)/bin/gitleaks"
runner="$root/tools/run-check.sh"

# 在本次运行自建的 Git 仓库内检测合成标记，不读取用户目录或配置。
bash "$runner" W44 P090 official 120 -- bash -euc '
    fixture="$EW_RUN_DIR/sample"
    config="$EW_RUN_DIR/gitleaks.toml"
    mkdir "$fixture"
    printf "%s\n" "[[rules]]" "id = \"course-synthetic\"" \
        "description = \"Synthetic course token\"" "regex = \"ALLWORKS_FAKE_[0-9a-f]{16}\"" > "$config"
    git -C "$fixture" init -q
    printf "%s\n" "fixture=ALLWORKS_FAKE_12a3bc567d8e90fa" > "$fixture/sample.txt"
    git -C "$fixture" add sample.txt
    git -C "$fixture" -c core.hooksPath=/dev/null -c user.name=AllWorks -c user.email=allworks@example.invalid commit -qm fixture
    if "$1" git --no-banner --redact=100 --config "$config" --report-format json \
        --report-path "$EW_RUN_DIR/detection.json" "$fixture"; then
        exit 1
    else
        test "$?" = 1
    fi
    /usr/bin/python3 - "$EW_RUN_DIR/detection.json" << "PY"
import json, sys
from pathlib import Path
report = Path(sys.argv[1]).read_text()
findings = json.loads(report)
assert len(findings) == 1 and findings[0]["RuleID"] == "course-synthetic"
assert "12a3bc567d8e90fa" not in report
print("synthetic_findings=1 redacted=true expected_exit=1")
PY
' _ "$bin"

bash "$runner" W44 P090 contract 120 -- bash -euc '
    folder="$EW_RUN_DIR/clean"
    mkdir "$folder"
    printf "%s\n" "fixture=non_secret" > "$folder/sample.txt"
    "$1" dir --no-banner --redact=100 --report-format json --report-path "$EW_RUN_DIR/clean.json" "$folder"
    /usr/bin/python3 - "$EW_RUN_DIR/clean.json" << "PY"
import json, pathlib, sys
path=pathlib.Path(sys.argv[1])
assert path.is_file()
assert json.loads(path.read_text()) == []
print("clean_findings=0")
PY
' _ "$bin"
