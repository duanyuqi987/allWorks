#!/usr/bin/env bash
set -euo pipefail
# 安装与源码标签匹配的原生 MAVSDK wheel 后检查运行环境和发行摘要。
rev=$(git -C "$EW_REPO" rev-parse HEAD)
install="$EW_ROOT/envs/P011/$rev"
uv="$EW_ROOT/envs/tools/uv-0.9.28/bin/uv"
"$uv" venv --allow-existing --python /usr/bin/python3 "$install"
cd "$EW_RUN_DIR"
printf '%s\n' 'mavsdk==4.7.0 --hash=sha256:852fd1c90aa657b4f3901603eac7efb2e67d3c1ebe3745ce1c825e6e02bcf55f' > wheel-requirements.txt
UV_CACHE_DIR="$EW_ROOT/cache/uv" "$uv" pip install --python "$install/bin/python" \
    --default-index https://pypi.org/simple -r wheel-requirements.txt
UV_CACHE_DIR="$EW_ROOT/cache/uv" "$uv" pip install --python "$install/bin/python" \
    --default-index https://pypi.org/simple pytest==8.3.5
"$uv" pip check --python "$install/bin/python"
"$uv" pip freeze --python "$install/bin/python" > "$EW_RUN_DIR/python-dependencies.txt"
"$install/bin/python" -c 'import mavsdk; print(mavsdk.__file__)'
