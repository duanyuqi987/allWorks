#!/usr/bin/env bash
set -euo pipefail
# 启动锁定的 PX4 SIH 模型，只读取仿真 uORB 及上游自检结果。
ip link set lo up
unset LD_LIBRARY_PATH
rev=$(git -C "$EW_REPO" rev-parse HEAD)
build="$EW_ROOT/cache/P001/$rev/build/px4_sitl_sih"
run="$EW_RUN_DIR"
cd "$run"
export PX4_SIM_MODEL=sihsim_quadx
export PX4_SIM_HOSTNAME=localhost
export PX4_UXRCE_DDS_NS=allworks_sih
export PX4_SIM_SPEED_FACTOR=1
sha256sum "$build/bin/px4" "$build/etc/init.d-posix/rcS" > inputs.sha256
bwrap --unshare-user --uid 1000 --gid 1000 --ro-bind / / --dev /dev --proc /proc --tmpfs /tmp \
    --bind "$run" "$run" --unshare-pid bash -euc '
        build=$1
        run=$2
        phase=$3
        cd "$run"
        export PATH="$build/bin:$PATH"
        px4 -d "$build/etc" > px4.log 2>&1 &
        simulator=$!
        trap "kill -TERM $simulator 2>/dev/null || true; wait $simulator 2>/dev/null || true" EXIT
        for _ in {1..72}; do
            if rg -q "Startup script returned successfully|startup script returned successfully" px4.log; then break; fi
            kill -0 "$simulator"
            sleep .25
        done
        rg -i "startup script returned successfully" px4.log
        if [[ "$phase" == test ]]; then
            px4-tests mathlib
            exit
        fi
        px4-listener vehicle_attitude -n 3 > vehicle_attitude.log
        grep -Eq "vehicle_attitude" vehicle_attitude.log
        test "$(grep -c "timestamp:" vehicle_attitude.log)" -ge 3
        if [[ "$phase" == contract ]]; then
            px4-listener vehicle_status -n 1 > vehicle_status.log
            rg "arming_state: 1" vehicle_status.log
        fi
        cat vehicle_attitude.log
    ' bash "$build" "$run" "${1:-official}"
