#!/usr/bin/env bash
set -euo pipefail
# 构建同一 AirSim 提交的原生 AirLib 和上游 SimpleFlight 测试入口。
rev=$(git -C "$EW_REPO" rev-parse HEAD)
src="$EW_ROOT/cache/P013/$rev"
out="$EW_ROOT/envs/P013/$rev"
mkdir -p "$EW_ROOT/cache/P013" "$out"
if [[ ! -d "$src/.git" ]]; then
    git clone --no-hardlinks --no-checkout "$EW_REPO" "$src"
    git -C "$src" checkout --detach "$rev"
fi
mkdir -p "$src/external/rpclib" "$src/AirLib/deps/eigen3"
if [[ ! -d "$src/external/rpclib/rpclib-2.3.0/.git" ]]; then
    git clone --depth=1 --branch v2.3.0 https://github.com/rpclib/rpclib.git \
        "$src/external/rpclib/rpclib-2.3.0"
fi
if [[ ! -e "$src/AirLib/deps/eigen3/Eigen" ]]; then
    ln -sT /usr/include/eigen3/Eigen "$src/AirLib/deps/eigen3/Eigen"
fi
git -C "$src/external/rpclib/rpclib-2.3.0" rev-parse HEAD > "$EW_RUN_DIR/rpclib-commit.txt"
dpkg-query -W libeigen3-dev
cmake -S "$src/cmake" -B "$out/build" "-DAIRSIM_ROOT=$src" \
    -DCMAKE_BUILD_TYPE=Release -DCMAKE_POLICY_VERSION_MINIMUM=3.5 "$@"
cmake --build "$out/build" --target AirLibUnitTests -j4
find "$out/build" -type f -name AirLibUnitTests -exec sha256sum {} + > "$EW_RUN_DIR/binary.sha256"
test -s "$EW_RUN_DIR/binary.sha256"
