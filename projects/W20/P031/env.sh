#!/usr/bin/env bash
set -euo pipefail
uv="$EW_ROOT/envs/tools/uv-0.9.28/bin/uv"
envdir="$EW_ROOT/envs/P031/replay-cpu"
arrow="$EW_ROOT/cache/P024/wheels/pyarrow-27.0.0-cp312-cp312-manylinux_2_28_x86_64.whl"
export UV_CACHE_DIR="$EW_ROOT/cache/uv"
if [[ ! -x "$envdir/bin/python" ]]; then
    "$uv" venv --python /home/ps/anaconda3/envs/lanyue-vla-dev/bin/python "$envdir"
fi
if [[ ! -f "$arrow" ]]; then
    arrow=pyarrow==27.0.0
fi
"$uv" pip install --python "$envdir/bin/python" --default-index https://pypi.org/simple \
    numpy==2.6.0 pandas==2.2.3 "$arrow" pytest==8.4.2 pyzmq==27.1.0 \
    msgpack==1.1.2 msgpack-numpy==0.4.8 tyro==0.9.35
"$uv" pip check --python "$envdir/bin/python"
"$uv" pip freeze --python "$envdir/bin/python" > "$EW_RUN_DIR/pip-freeze.txt"
"$envdir/bin/python" -c 'import pandas, pyarrow, zmq; print(pandas.__version__, pyarrow.__version__, zmq.__version__)'
"${P031_FFMPEG:-/home/ps/anaconda3/envs/lanyue-vla-robocasa/bin/ffmpeg}" -version > "$EW_RUN_DIR/ffmpeg.txt"
