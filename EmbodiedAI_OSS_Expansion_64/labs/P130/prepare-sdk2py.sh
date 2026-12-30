#!/usr/bin/env bash
set -euo pipefail

runtime="$EW_ROOT/envs/P130/sdk2py"
sdk=814556d15970dd2ecf1c9984e845ca02ab07e206
archive="$runtime/sdk2py-814556d.tar.gz"
hash=5224e774cf7a2ff784b957685225300f9e9627eb0b4fe5a76b8146a4fcbf4743
python=${P130_SDK_PYTHON:-/home/ps/anaconda3/envs/isaaclab/bin/python}
export PIP_CONFIG_FILE=/dev/null PIP_EXTRA_INDEX_URL= PIP_CACHE_DIR="$runtime/pip-cache"
mkdir -p "$runtime"

# 复用经过哈希核对的官方源码归档和 PyPI wheel。
if [[ ! -f "$archive" ]]; then
    curl --fail --silent --show-error --retry 2 --max-time 90 \
        "https://codeload.github.com/unitreerobotics/unitree_sdk2_python/tar.gz/$sdk" -o "$archive"
fi
printf '%s  %s\n' "$hash" "$archive" | sha256sum --check -
if [[ ! -d "$runtime/unitree_sdk2_python-$sdk" ]]; then
    tar -xzf "$archive" -C "$runtime"
fi
wheel=cyclonedds-0.10.2-cp310-cp310-manylinux_2_17_x86_64.manylinux2014_x86_64.whl
if [[ ! -f "$runtime/$wheel" ]]; then
    curl --fail --silent --show-error --retry 2 --max-time 90 \
        "https://files.pythonhosted.org/packages/c1/23/6d8b2630e0c1f24b84c414572ca16b728c69f0d81d974756b4bf0e990afe/$wheel" \
        -o "$runtime/$wheel"
fi
"$python" -B -m pip --disable-pip-version-check install --no-index --find-links "$runtime" \
    --no-deps --no-compile --require-hashes --upgrade --target "$runtime/python" \
    -r "$EW_LAB/sdk2py-requirements.lock"
