#!/usr/bin/env bash
set -euo pipefail
repo="$EW_ROOT/upstream/W36/P063"
rev=$(git -C "$repo" rev-parse HEAD)
envdir="$EW_ROOT/envs/P063/$rev"
source="$EW_ROOT/cache/P063/source-$rev"
uv="$EW_ROOT/envs/P064/build-tools/bin/uv"
if [[ ! -x "$uv" ]]; then
    uv="$EW_ROOT/envs/tools/uv-0.9.28/bin/uv"
fi
export UV_CACHE_DIR="$EW_ROOT/cache/uv"
if [[ ! -x "$envdir/bin/python" ]]; then
    "$uv" venv --python /home/ps/anaconda3/envs/lanyue-vla-dev/bin/python "$envdir"
fi
if [[ ! -f "$source/pyproject.toml" ]]; then
    mkdir -p "$source"
    git -C "$repo" archive "$rev" | tar -x -C "$source"
fi
wheel="$EW_ROOT/assets/P063/torch-2.8.0+cpu-cp312-cp312-manylinux_2_28_x86_64.whl"
printf '%s  %s\n' cb9a8ba8137ab24e36bf1742cb79a1294bd374db570f09fc15a5e1318160db4e "$wheel" | sha256sum -c -
"$uv" pip install --python "$envdir/bin/python" --default-index https://pypi.org/simple \
    --index https://download.pytorch.org/whl/cpu "$wheel" torchaudio==2.8.0+cpu
uv_options=()
if [[ ${1:-} == --resolve ]]; then
    uv_options+=(--dry-run)
fi
if [[ -d "$EW_ROOT/cache/P063/wheels" ]]; then
    uv_options+=(--find-links "$EW_ROOT/cache/P063/wheels")
fi
"$uv" pip install --python "$envdir/bin/python" --default-index https://pypi.org/simple \
    "${uv_options[@]}" \
    'anyio>=4,<5' 'certifi>=2026.10.19' 'fastapi>=0.115' 'huggingface-hub>=0.34' 'httpx2>=2.12' \
    'jsonschema>=4' nltk==3.10.4 numpy==2.6.0 openai==3.48.0 onnxruntime==1.32.0 'pillow>=10' \
    'pydantic>=2' 'PyYAML>=6,<7' 'rich>=13' 'scipy>=1.10' 'sounddevice>=0.5' soundfile==0.13.1 \
    'pywebrtc-audio>=0.2,<0.3' 'soxr>=0.3.2' transformers==5.20.2 'uvicorn>=0.30' 'websockets>=12' \
    'faster-whisper>=1.0.3' ctranslate2==4.9.5 'kokoro>=0.9.2' lingua-language-detector==2.2.0 \
    'pytest>=8.3.5' 'pytest-asyncio>=0.26' \
    https://github.com/explosion/spacy-models/releases/download/en_core_web_sm-3.8.0/en_core_web_sm-3.8.0-py3-none-any.whl
if [[ ${1:-} == --resolve ]]; then
    exit 0
fi
"$uv" pip install --python "$envdir/bin/python" --no-deps -e "$source"
"$uv" pip freeze --python "$envdir/bin/python" > "$EW_RUN_DIR/pip-freeze.txt"
"$envdir/bin/python" -c 'import torch, torchaudio, faster_whisper, kokoro; print(torch.__version__, torchaudio.__version__); assert not torch.cuda.is_available()'
