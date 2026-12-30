#!/usr/bin/env bash
set -euo pipefail
repo="$EW_ROOT/upstream/W19/P030"
build="$EW_ROOT/envs/P030/cpu-native"
base="$repo/src/holosoma_inference"
preset="$base/holosoma_cpp/config/inference/g1-29dof-loco.yaml"
model="$base/holosoma_inference/models/loco/g1_29dof/fastsac_g1_29dof.onnx"
if [[ ${1:-} == --upstream ]]; then
    exec ctest --test-dir "$build" --output-on-failure -j4
fi
sha256sum "$preset" "$model" "$build/ExampleApp" > "$EW_RUN_DIR/inputs.sha256"
if [[ ${1:-} == --contract ]]; then
    exec /usr/bin/python3 "$EW_ROOT/projects/W19/P030/contract.py" "$build/ExampleApp" "$preset" "$model"
fi
exec "$build/ExampleApp" "$preset" "$model"
