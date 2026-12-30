#!/usr/bin/env bash
set -euo pipefail
lab=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P)
root=$(cd -- "$lab/../.." && pwd -P)
cache="$root/cache/P105"
venv="$root/envs/P105/venv"
mkdir -p "$cache/wheels" "$cache/tmp"
unset PYTHONPATH PYTHONHOME
export PIP_CONFIG_FILE=/dev/null PIP_CACHE_DIR="$cache/pip" TMPDIR="$cache/tmp"
export PYTHONNOUSERSITE=1 PYTHONDONTWRITEBYTECODE=1

if [[ "${1:-}" == --fetch ]]; then
    /usr/bin/python3 -m pip --disable-pip-version-check download --index-url https://pypi.org/simple \
        --only-binary=:all: --require-hashes --dest "$cache/wheels" -r "$lab/requirements.lock"
elif [[ $# != 0 ]]; then
    printf 'usage: bash setup.sh [--fetch]\n' >&2
    exit 2
fi

if [[ ! -x "$venv/bin/python" ]]; then
    /usr/bin/python3 -m venv "$venv"
fi
"$venv/bin/python" -m pip --disable-pip-version-check install --no-index --find-links "$cache/wheels" \
    --only-binary=:all: --require-hashes -r "$lab/requirements.lock"
"$venv/bin/python" -m pip check
"$venv/bin/python" -m pip freeze
