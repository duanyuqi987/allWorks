#!/usr/bin/env bash
set -euo pipefail
# 保留官方位置传感器样例的物理场景与控制器，将场地依赖指向同版的本机 PROTO。
example=/opt/webots/projects/samples/devices
project=/tmp/official-project
world="$project/worlds/position_sensor.wbt"
mkdir -p "$project/worlds"
ln -s "$example/controllers" "$project/controllers"
sha256sum "$example/worlds/position_sensor.wbt" \
    "$example/controllers/position_sensor/position_sensor" > /out/official-inputs.sha256
/usr/bin/python3 - "$example/worlds/position_sensor.wbt" "$world" <<'PY'
from difflib import unified_diff
from hashlib import sha256
from pathlib import Path
import re
import sys

source, world = map(Path, sys.argv[1:])
project = world.parent.parent
protos = (
    'projects/objects/floors/protos/RectangleArena.proto',
    'projects/objects/floors/protos/Floor.proto',
    'projects/objects/solids/protos/SolidBox.proto',
    'projects/appearances/protos/Parquetry.proto',
    'projects/appearances/protos/BrushedAluminium.proto',
)
with Path('/out/official-inputs.sha256').open('a') as lock:
    for relative in protos:
        original = Path('/upstream') / relative
        staged = project / relative
        staged.parent.mkdir(parents=True, exist_ok=True)
        data = original.read_bytes()
        staged.write_text(data.decode().replace('webots://projects/', f'{project}/projects/'))
        lock.write(f'{sha256(data).hexdigest()}  {original}\n')

before = source.read_text()
after = re.sub(r'(?m)^EXTERNPROTO "[^"]*/TexturedBackground(?:Light)?\.proto"\n', '', before)
after = re.sub(r'(?m)^EXTERNPROTO "[^"]*/RectangleArena\.proto"', f'EXTERNPROTO "{project}/{protos[0]}"', after)
after = after.replace('TexturedBackground {\n}', 'Background { skyColor [ 0.8 0.8 0.8 ] }')
after = after.replace('TexturedBackgroundLight {\n}', 'DirectionalLight { direction -1 -1 -2 }')
after = after.replace('RectangleArena {\n}', 'RectangleArena {\n  floorAppearance PBRAppearance {}\n  wallAppearance PBRAppearance {}\n}')
after = after.replace('RotationalMotor {', 'RotationalMotor {\n          sound ""')
assert before != after and f'EXTERNPROTO "{project}/{protos[0]}"' in after
world.write_text(after)
Path('/out/world-localization.patch').write_text(''.join(unified_diff(before.splitlines(keepends=True), after.splitlines(keepends=True), fromfile=str(source), tofile=str(world))))
PY

# 官方示例持续运行。收集有限时间窗口的数据后结束，另按信号质量判定功能。
code=0
xvfb-run -a -e /dev/stderr timeout --foreground --kill-after=3s --signal=INT 8s /opt/webots/webots \
    --batch --mode=realtime --no-rendering --stdout --stderr "$world" > /out/official.log 2>&1 || code=$?
printf '%s\n' "$code" > /out/official-process-exit-code.txt
test "$code" = 124 || test "$code" = 0
/usr/bin/python3 - <<'PY'
from math import isfinite
from pathlib import Path
import json
import re

log = Path('/out/official.log').read_text()
assert 'position_sensor: Starting controller:' in log
assert 'Error downloading EXTERNPROTO' not in log and 'Skipped unknown' not in log
number = r'[+-]?\d+(?:\.\d+)?(?:[eE][+-]?\d+)?'
samples = [(float(angle), float(command)) for angle, command in
           re.findall(rf'Position: ({number}) -> control force: ({number})', log)]
assert len(samples) >= 10 and all(isfinite(angle) and isfinite(command) for angle, command in samples), len(samples)
angles, commands = zip(*samples)
assert max(angles) - min(angles) > 1e-5 and max(map(abs, commands)) <= 100.0
print(json.dumps({'samples': len(samples), 'position_min_rad': min(angles), 'position_max_rad': max(angles),
                  'peak_command_magnitude': max(map(abs, commands)), 'sample_world': 'position_sensor.wbt'}))
PY
