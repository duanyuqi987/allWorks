#!/usr/bin/env bash
set -euo pipefail
# 编译发行标签自带的 DiffDrive GTest，链接容器内同版 Gazebo 二进制库。
build=/tmp/upstream-build
test_root=/upstream/test
mkdir -p "$build/test"
ln -s /usr/lib/x86_64-linux-gnu/gz-sim-8/plugins "$build/lib"
sed -e 's|${PROJECT_SOURCE_DIR}|/upstream|g' -e 's|${CMAKE_BINARY_DIR}|/tmp/upstream-build|g' \
    -e 's|@CMAKE_BINARY_DIR@|/tmp/upstream-build|g' -e 's|${CMAKE_VERSION}|packaged-gz-sim|g' \
    "$test_root/test_config.hh.in" > "$build/test_config.hh"
sha256sum "$test_root"/integration/diff_drive_system.cc "$test_root"/helpers/{Relay.hh,EnvTestFixture.hh} \
    "$test_root"/plugins/{MockSystem.hh,MockSystem.cc} "$test_root"/test_config.hh.in \
    "$test_root"/worlds/diff_drive.sdf > /out/test-inputs.sha256
read -r -a includes <<< "$(pkg-config --cflags gz-sim8 gz-plugin2-register gtest_main)"
read -r -a libraries <<< "$(pkg-config --libs gz-sim8 gz-plugin2-register gtest_main)"
c++ -std=c++17 -O1 -I"$build" "${includes[@]}" \
    "$test_root/integration/diff_drive_system.cc" "$test_root/plugins/MockSystem.cc" \
    -o "$build/diff-drive-test" "${libraries[@]}"
"$build/diff-drive-test" --gtest_filter='*/DiffDriveTest.OdomFrameId/*:*/DiffDriveTest.Pose_VFrameId/*' \
    --gtest_output=xml:/out/diff-drive-test.xml
/usr/bin/python3 - <<'PY'
from xml.etree import ElementTree

result = ElementTree.parse('/out/diff-drive-test.xml').getroot()
names = {test.get('name') for test in result.iter('testcase')}
assert names == {'OdomFrameId/0', 'Pose_VFrameId/0'}, names
assert result.get('tests') == '2' and result.get('failures') == result.get('errors') == '0'
print('upstream_gtest_passed=2')
PY
