#!/usr/bin/env bash
set -euo pipefail
repo="$EW_ROOT/upstream/W19/P030"
target="$EW_ROOT/envs/P030/cpu-native"
cmake -S "$repo/src/holosoma_inference/holosoma_cpp" -B "$target" \
    -DHOLOSOMA_WITH_UNITREE_SDK=OFF -DHOLOSOMA_WITH_TENSORRT=OFF \
    -DHOLOSOMA_BUILD_RUNNER=OFF -DHOLOSOMA_BUILD_TESTS=ON \
    -DHOLOSOMA_BUILD_PYTHON=OFF -DGTest_DIR=/usr/lib/x86_64-linux-gnu/cmake/GTest \
    -DONNXRUNTIME_ROOT="$EW_ROOT/cache/P030/onnxruntime-linux-x64-1.30.0" \
    -DPython_EXECUTABLE="$EW_ROOT/envs/P030/build-tools/bin/python"
cmake --build "$target" --parallel 5
cmake --version > "$EW_RUN_DIR/cmake-version.txt"
c++ --version > "$EW_RUN_DIR/compiler.txt"
cmake -LA -N "$target" > "$EW_RUN_DIR/cmake-cache.txt"
