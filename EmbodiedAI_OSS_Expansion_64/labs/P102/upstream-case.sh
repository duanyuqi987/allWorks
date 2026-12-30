#!/usr/bin/env bash
set -euo pipefail
# 使用 R2025a 上游的测试世界、C 断言和 Python 测试监督器执行单项 API 回归。
case_name=supervisor_get_position_orientation_pose
root=/tmp/webots-tests
source=/upstream/tests
controller="$root/api/controllers/$case_name"
world="$root/api/worlds/$case_name.wbt"
world_source="$source/api/worlds/$case_name.wbt"
mkdir -p "$controller" "$root/api/worlds" "$root/default" "$root/lib" \
    "$root/api/controllers/test_suite_supervisor"
cp "$source/api/controllers/$case_name/$case_name.c" "$controller/"
cp "$source/lib/"{ts_assertion,ts_utils}.h "$root/lib/"
cp -r "$source/default/protos" "$root/default/"
cp "$source/default/controllers/test_suite_supervisor/test_suite_supervisor.py" \
    "$root/api/controllers/test_suite_supervisor/"
sed "s#webots://tests/default/protos/#$root/default/protos/#g" "$world_source" > "$world"
diff -u "$world_source" "$world" > /out/world-localization.patch || test "$?" -eq 1

# 生成上游单用例调度所需的世界索引与结果文件。
printf '%s\n' "$world" > "$root/api/worlds.txt"
printf '0\n' > "$root/api/worlds_index.txt"
printf '0\n' > "$root/world_counter.txt"
touch "$root/output.txt"
cc -std=gnu11 -O1 -I/opt/webots/include/controller/c "$controller/$case_name.c" \
    -L/opt/webots/lib/controller -Wl,-rpath,/opt/webots/lib/controller -lController -lm -o "$controller/$case_name"
export WEBOTS_TEST_SUITE=1
xvfb-run -a -e /dev/stderr /opt/webots/webots --batch --mode=fast --no-rendering --stdout --stderr \
    "$world"
cp "$root/output.txt" /out/upstream-results.txt
test "$(cat "$root/world_counter.txt")" = 1
test "$(cat /out/upstream-results.txt)" = "OK: $case_name"
cat /out/upstream-results.txt
