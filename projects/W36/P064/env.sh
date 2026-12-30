#!/usr/bin/env bash
set -euo pipefail
bootstrap="$EW_ROOT/envs/tools/uv-0.9.28/bin/uv"
tools_env="$EW_ROOT/envs/P064/build-tools"
uv="$tools_env/bin/uv"
commit=2679150eefca398121e6d8685977dd139aee73b0
envdir="$EW_ROOT/envs/P064/$commit"
source="$envdir/source"
export UV_CACHE_DIR="$EW_ROOT/cache/uv" UV_PROJECT_ENVIRONMENT="$envdir"
if [[ ! -f "$source/pyproject.toml" ]]; then
    mkdir -p "$source"
    git -C "$EW_ROOT/upstream/W36/P064" archive "$commit" | tar -x -C "$source"
fi
cache="$EW_ROOT/cache/P064"
headers="$cache/gi-introspection"
deb=libgirepository1.0-dev_1.72.0-1_amd64.deb
sha=22d8c70cb7b3a0499bd80f87f755abdeba156a1373eb5060274c6b1a6bd0ff09
mkdir -p "$cache"
if [[ ! -s "$cache/$deb" ]]; then
    curl --disable --location --fail --retry 2 --max-time 40 --silent --show-error \
        --output "$cache/$deb.part" "https://archive.ubuntu.com/ubuntu/pool/main/g/gobject-introspection/$deb"
    printf '%s  %s\n' "$sha" "$cache/$deb.part" | sha256sum -c -
    mv "$cache/$deb.part" "$cache/$deb"
fi
printf '%s  %s\n' "$sha" "$cache/$deb" | sha256sum -c -
dpkg-deb -x "$cache/$deb" "$headers"
gi_lib="$headers/usr/lib/x86_64-linux-gnu"
ln -sfn /usr/lib/x86_64-linux-gnu/libgirepository-1.0.so.1 "$gi_lib/libgirepository-1.0.so"
export PKG_CONFIG_PATH="$gi_lib/pkgconfig"
sed -i "s|^prefix=/usr$|prefix=$headers/usr|" "$gi_lib/pkgconfig/gobject-introspection-1.0.pc"
pkg-config --cflags --libs gobject-introspection-1.0
if [[ ! -x "$uv" ]]; then
    "$bootstrap" venv --python /usr/bin/python3 "$tools_env"
    "$bootstrap" pip install --python "$tools_env/bin/python" --default-index https://pypi.org/simple uv==0.13.4
fi
"$uv" --version
"$uv" sync --frozen --project "$source" --group dev \
    --python /home/ps/anaconda3/envs/lanyue-vla-dev/bin/python
"$uv" pip install --python "$envdir/bin/python" --default-index https://pypi.org/simple mujoco==3.3.0
"$uv" pip freeze --python "$envdir/bin/python" > "$EW_RUN_DIR/pip-freeze.txt"
sha256sum "$cache/$deb" > "$EW_RUN_DIR/gi-headers.sha256"
"$envdir/bin/python" -c 'import mujoco, reachy_mini, reachy_mini_conversation_app; print(reachy_mini.__file__, mujoco.__version__)'
