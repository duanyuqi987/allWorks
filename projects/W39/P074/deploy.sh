#!/usr/bin/env bash
set -euo pipefail
: "${EW_ROOT:?}" "${EW_RUN_DIR:?}"
checked="$EW_ROOT/upstream/W39/P074"
commit=$(git -C "$checked" rev-parse HEAD)
cache="$EW_ROOT/cache/P074"
source="$cache/checkout-$commit"
venv="$EW_ROOT/envs/P074/$commit"
uv="$EW_ROOT/envs/tools/uv-0.9.28/bin/uv"
mkdir -p "$cache" "$EW_ROOT/envs/P074"
export UV_CACHE_DIR="$cache/uv" UV_NO_PROGRESS=1 GIT_TERMINAL_PROMPT=0
export UV_CONCURRENT_DOWNLOADS=4 UV_HTTP_TIMEOUT=150 UV_HTTP_RETRIES=4
if [[ ! -d "$source/.git" ]]; then
    git clone --shared "$checked" "$source"
    git -C "$source" checkout --detach "$commit"
fi
[[ $(git -C "$source" rev-parse HEAD) == "$commit" ]]
release=v3.8.0
tag=$(git ls-remote --tags https://github.com/PaddlePaddle/PaddleOCR.git "refs/tags/$release")
printf '%s\n' "$tag" > "$EW_RUN_DIR/release-ref.tsv"
[[ "${tag%%$'\t'*}" == "$commit" ]]
if ! git -C "$source" show-ref --verify --quiet "refs/tags/$release"; then
    git -C "$source" tag "$release" "$commit"
fi

paddle=paddlepaddle==3.3.1
opencv=opencv-contrib-python==4.10.0.84
paddle_file="$cache/paddlepaddle-3.3.1-cp310-cp310-manylinux1_x86_64.whl"
opencv_file="$cache/opencv_contrib_python-4.10.0.84-cp37-abi3-manylinux_2_17_x86_64.manylinux2014_x86_64.whl"
if [[ -s "$paddle_file" ]]; then
    printf '%s  %s\n' 6747e81b4ab46c9caaae248f7b9999ccd4d5bb3ca9083173b0ce4c14e4a68db5 "$paddle_file" \
        >> "$EW_RUN_DIR/wheels.sha256"
    paddle="$paddle_file"
fi
if [[ -s "$opencv_file" ]]; then
    printf '%s  %s\n' a261223db41f6e512d76deaf21c8fcfb4fbbcbc2de62ca7f74a05f2c9ee489ef "$opencv_file" \
        >> "$EW_RUN_DIR/wheels.sha256"
    opencv="$opencv_file"
fi
if [[ -s "$EW_RUN_DIR/wheels.sha256" ]]; then
    sha256sum -c "$EW_RUN_DIR/wheels.sha256"
fi
[[ -x "$venv/bin/python" ]] || "$uv" venv --python /usr/bin/python3 "$venv"
"$uv" pip install --python "$venv/bin/python" --default-index https://pypi.org/simple --reinstall-package paddleocr \
    "$paddle" "$opencv" "paddlex[ocr-core]==3.8.0" pytest==8.3.5 "$source"
"$uv" pip check --python "$venv/bin/python"
"$uv" pip freeze --python "$venv/bin/python" > "$EW_RUN_DIR/pip-freeze.txt"
export PADDLE_PDX_DISABLE_MODEL_SOURCE_CHECK=True PADDLE_PDX_CACHE_HOME="$cache/models"
"$venv/bin/python" - <<'PY'
import paddle
from paddleocr import PaddleOCR

paddle.set_device("cpu")
print("Paddle",paddle.__version__,"device",paddle.device.get_device(),PaddleOCR.__module__)
print("CPU tensor", (paddle.ones([2,2])*3).numpy().tolist())
PY
