#!/usr/bin/env bash
set -euo pipefail
uv="$EW_ROOT/envs/tools/uv-0.9.28/bin/uv"
sdk="$EW_ROOT/cache/P027/unitree_sdk2_python"
rev=814556d15970dd2ecf1c9984e845ca02ab07e206
envdir="$EW_ROOT/envs/P027/sim2sim-cpu"
export UV_CACHE_DIR="$EW_ROOT/cache/uv"
if [[ ! -d "$sdk/.git" ]]; then
    mkdir -p "$sdk"
    git -C "$sdk" init
    git -C "$sdk" remote add origin https://github.com/unitreerobotics/unitree_sdk2_python.git
fi
if [[ "$(git -C "$sdk" rev-parse --verify HEAD 2>/dev/null || true)" != "$rev" ]]; then
    git -C "$sdk" fetch --depth=1 origin "$rev"
    git -C "$sdk" checkout --detach "$rev"
fi
git -C "$sdk" rev-parse HEAD > "$EW_RUN_DIR/sdk-commit.txt"
sha256sum "$sdk/unitree_sdk2py/utils/lib/crc_amd64.so" > "$EW_RUN_DIR/sdk-native.sha256"
if [[ ! -x "$envdir/bin/python" ]]; then
    "$uv" venv --python /usr/bin/python3 "$envdir"
fi
"$uv" pip install --python "$envdir/bin/python" --default-index https://pypi.org/simple \
    mujoco==3.13.0 numpy==1.26.4 scipy==1.15.3 onnxruntime==1.23.2 PyYAML==6.0.2 \
    pygame==2.6.1 loguru==0.7.3 sshkeyboard==2.3.1 termcolor==2.5.0 cyclonedds==0.10.2 \
    opencv-python==4.10.0.84 \
    -e "$sdk"
"$uv" pip check --python "$envdir/bin/python"
"$uv" pip freeze --python "$envdir/bin/python" > "$EW_RUN_DIR/pip-freeze.txt"
set +u
source /opt/ros/humble/setup.bash
set -u
"$envdir/bin/python" -c 'import mujoco, onnxruntime, rclpy; from unitree_sdk2py.utils.crc import CRC; CRC(); print(mujoco.__version__,onnxruntime.get_available_providers(), rclpy.__file__)'
