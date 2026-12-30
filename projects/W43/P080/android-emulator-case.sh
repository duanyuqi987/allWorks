#!/usr/bin/env bash
set -euo pipefail

# 由课程运行器进入独立网络与进程空间后启动无头模拟器。
sdk="$EW_ROOT/envs/P080/sdk"
work="$EW_RUN_DIR/android"
fixture="$EW_ROOT/projects/W43/P080/android-fixture"
export ANDROID_HOME="$sdk" ANDROID_SDK_ROOT="$sdk"
export ANDROID_USER_HOME="$work/user" ANDROID_AVD_HOME="$work/avd"
export MOBILEMCP_LEGACY_ROBOT=1 MOBILEMCP_DISABLE_TELEMETRY=1
mkdir -p "$ANDROID_USER_HOME" "$ANDROID_AVD_HOME/course.avd" "$work"/{classes,dex}
short_mobile=$(mktemp -d /tmp/allworks-P080.XXXXXX)
export MOBILECLI_HOME="$short_mobile"
adb=("$sdk/platform-tools/adb")
build_tools="$sdk/build-tools/34.0.0"
jar="$sdk/platforms/android-34/android.jar"

close_emulator() {
    "${adb[@]}" -s emulator-5554 emu kill >/dev/null 2>&1 || true
    if [[ -n ${emu_pid:-} ]]; then
        wait "$emu_pid" || true
    fi
    "${adb[@]}" kill-server >/dev/null 2>&1 || true
    mv -T "$short_mobile" "$work/mobilecli"
}
trap close_emulator EXIT
ip link set lo up
javac --release 8 -classpath "$jar" -d "$work/classes" "$fixture/CounterActivity.java"
"$build_tools/d8" --min-api 26 --lib "$jar" --output "$work/dex" \
    "$work/classes/org/allworks/course/counter/CounterActivity.class"
"$build_tools/aapt2" link -I "$jar" --manifest "$fixture/AndroidManifest.xml" -o "$work/unsigned.apk"
zip -q -j "$work/unsigned.apk" "$work/dex/classes.dex"
keytool -genkeypair -noprompt -alias fixture -keyalg RSA -keysize 2048 -validity 30 \
    -dname 'CN=Local Course Fixture' -keystore "$work/fixture.jks" -storepass emulator-fixture \
    -keypass emulator-fixture > "$work/keytool.log" 2>&1
"$build_tools/apksigner" sign --ks "$work/fixture.jks" --ks-pass pass:emulator-fixture \
    --out "$work/counter.apk" "$work/unsigned.apk"

cat > "$ANDROID_AVD_HOME/course.ini" <<EOF
avd.ini.encoding=UTF-8
path=$ANDROID_AVD_HOME/course.avd
target=android-34
EOF
cat > "$ANDROID_AVD_HOME/course.avd/config.ini" <<EOF
AvdId=course
abi.type=x86_64
image.sysdir.1=system-images/android-34/default/x86_64/
tag.id=default
tag.display=Default
hw.cpu.arch=x86_64
hw.cpu.ncore=2
hw.ramSize=2048
hw.lcd.width=720
hw.lcd.height=1280
hw.lcd.density=320
disk.dataPartition.size=2G
EOF
"$sdk/emulator/emulator" -avd course -port 5554 -accel on -no-window -gpu swiftshader_indirect \
    -no-snapshot -no-boot-anim -no-audio -camera-back none -camera-front none \
    > "$work/emulator.log" 2>&1 &
emu_pid=$!
booted=
for _ in {1..100}; do
    kill -0 "$emu_pid" 2>/dev/null || break
    if [[ $("${adb[@]}" -s emulator-5554 shell getprop sys.boot_completed 2>/dev/null | tr -d '\r') == 1 ]]; then
        booted=1
        break
    fi
    sleep 2
done
[[ "$booted" == 1 ]]
"${adb[@]}" -s emulator-5554 shell input keyevent 82
"${adb[@]}" -s emulator-5554 install "$work/counter.apk"
source="$EW_ROOT/envs/P080/$(git -C "$EW_REPO" rev-parse HEAD)/source"
/usr/bin/python3 "$EW_ROOT/projects/W43/P080/android-mcp-check.py" "$source/lib/index.js"
