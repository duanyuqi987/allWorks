#!/usr/bin/env bash
set -euo pipefail
uv="$EW_ROOT/envs/tools/uv-0.9.28/bin/uv"
envdir="$EW_ROOT/envs/P030/build-tools"
cache="$EW_ROOT/cache/P030"
runtime=onnxruntime-linux-x64-1.30.0
package="$cache/$runtime.tgz"
checksum=a5ed5a3cac51fbb2e90da632ae43d19212faaa20e76484e62bcb7c23ddb3b3fd
export UV_CACHE_DIR="$EW_ROOT/cache/uv"
mkdir -p "$cache"
if [[ ! -s "$package" ]]; then
    curl --disable --location --fail --retry 2 --max-time 75 \
        --output "$package.part" "https://github.com/microsoft/onnxruntime/releases/download/v1.30.0/$runtime.tgz"
    printf '%s  %s\n' "$checksum" "$package.part" | sha256sum -c -
    mv "$package.part" "$package"
fi
printf '%s  %s\n' "$checksum" "$package" | sha256sum -c -
tar -xzf "$package" -C "$cache"
sha256sum "$package" > "$EW_RUN_DIR/runtime.sha256"
if [[ ! -x "$envdir/bin/python" ]]; then
    "$uv" venv --python /home/ps/anaconda3/envs/lanyue-vla-dev/bin/python "$envdir"
fi
wheel=$(/usr/bin/python3 "$EW_ROOT/projects/W19/P030/fetch_wheel.py")
"$uv" pip install --python "$envdir/bin/python" --default-index https://pypi.org/simple "$wheel"
"$uv" pip freeze --python "$envdir/bin/python" > "$EW_RUN_DIR/pip-freeze.txt"
"$envdir/bin/python" -c 'import onnx; print(onnx.__version__)'
