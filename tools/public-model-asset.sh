#!/usr/bin/env bash
set -euo pipefail

(( $# == 2 )) || { printf 'usage: public-model-asset.sh URL PROJECT/FILENAME\n' >&2; exit 2; }
: "$EW_ROOT" "$EW_RUN_DIR"
url=$1 relative=$2
[[ "$url" == https://huggingface.co/* && "$relative" =~ ^P[0-9]{3}/[A-Za-z0-9_.-]+$ ]]
file="$EW_ROOT/assets/$relative"
mkdir -p -- "$(dirname -- "$file")"
if [[ ! -s "$file" ]]; then
    staged="$EW_RUN_DIR/asset.part"
    curl --fail --silent --show-error --location --retry 1 --max-time 560 "$url" -o "$staged"
    [[ -s "$staged" ]]
    mv -T --no-clobber -- "$staged" "$file"
fi
sha256sum "$file" | tee "$EW_RUN_DIR/assets.sha256"
stat -c '%s bytes' "$file"
