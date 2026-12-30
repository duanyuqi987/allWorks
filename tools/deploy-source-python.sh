#!/usr/bin/env bash
set -euo pipefail

: "${EW_ROOT:?run via run-check.sh}" "${EW_REPO:?}" "${EW_RUN_DIR:?}" "${EW_PROJECT:?}"
(( $# >= 2 )) || { printf 'usage: deploy-source-python.sh PYTHON SUBDIR [REQUIREMENT ...]\n' >&2; exit 2; }
interpreter=$1 source_subdir=$2
shift 2
revision=$(git -C "$EW_REPO" rev-parse HEAD)
target="$EW_ROOT/envs/$EW_PROJECT/$revision"
source="$target/source"
uv="$EW_ROOT/envs/tools/uv-0.9.28/bin/uv"
export UV_CACHE_DIR="$EW_ROOT/cache/uv"
mkdir -p -- "$(dirname -- "$target")"
exec 9>"$(dirname -- "$target")/.$revision.venv.lock"
flock -x 9

if [[ ! -x "$target/bin/python" ]]; then
    "$uv" venv --python "$interpreter" "$target"
fi
if [[ ! -d "$source" ]]; then
    staging="$EW_RUN_DIR/source"
    mkdir -- "$staging"
    git -C "$EW_REPO" archive HEAD | tar -x -C "$staging"
    mv -T -- "$staging" "$source"
fi
package=$(realpath -- "$source/$source_subdir")
[[ -d "$package" && ( "$package" == "$source" || "$package" == "$source/"* ) ]]
"$uv" pip install --python "$target/bin/python" --default-index https://pypi.org/simple \
    -e "$package" "$@"
"$uv" pip check --python "$target/bin/python"
"$uv" pip freeze --python "$target/bin/python" > "$EW_RUN_DIR/pip-freeze.txt"
"$target/bin/python" -VV > "$EW_RUN_DIR/python.txt"
