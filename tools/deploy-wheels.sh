#!/usr/bin/env bash
set -euo pipefail

(( $# >= 4 )) || { printf 'usage: deploy-wheels.sh PROJECT REV INDEX REQUIREMENT [REQUIREMENT ...]\n' >&2; exit 2; }
: "${EW_ROOT:?run via run-check.sh}" "${EW_RUN_DIR:?run via run-check.sh}"
project=$1 revision=$2 index=$3
shift 3
[[ "$project" =~ ^(P[0-9]{3}|W[0-9]{2})$ && "$revision" =~ ^[a-zA-Z0-9_-]+$ ]]
target="$EW_ROOT/envs/$project/$revision"
cache="$EW_ROOT/cache/wheels/$project/$revision"
mkdir -p -- "$cache" "$(dirname -- "$target")"
exec 9>"$(dirname -- "$target")/.$revision.venv.lock"
flock -x 9

interpreter=${EW_PYTHON:-/usr/bin/python3}
[[ -x "$target/bin/python" ]] || "$interpreter" -m venv "$target"
python="$target/bin/python"
export PIP_CONFIG_FILE=/dev/null PIP_DISABLE_PIP_VERSION_CHECK=1 PIP_NO_CACHE_DIR=1
"$python" -m pip download --only-binary=:all: --index-url "$index" --dest "$cache" "$@"
(cd -- "$cache" && sha256sum ./*.whl) > "$EW_RUN_DIR/wheels.sha256"
"$python" -m pip install --no-index --find-links "$cache" "$@"
"$python" -m pip check
"$python" -m pip freeze --all > "$EW_RUN_DIR/pip-freeze.txt"
"$python" -VV > "$EW_RUN_DIR/python.txt"
