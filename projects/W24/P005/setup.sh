#!/usr/bin/env bash
set -euo pipefail
# 使用官方 Python 绑定把飞控算法编译为主机共享库。
rev=$(git -C "$EW_REPO" rev-parse HEAD)
install="$EW_ROOT/envs/P005/$rev"
src="$EW_ROOT/cache/P005/$rev"
uv="$EW_ROOT/envs/tools/uv-0.9.28/bin/uv"
if [[ ! -d "$src/.git" ]]; then
    git clone --no-hardlinks --no-checkout "$EW_REPO" "$src"
    git -C "$src" remote set-url origin "$(git -C "$EW_REPO" remote get-url origin)"
    git -C "$src" checkout --detach "$rev"
fi
"$uv" venv --allow-existing --python /usr/bin/python3 "$install"
UV_CACHE_DIR="$EW_ROOT/cache/uv" "$uv" pip install --python "$install/bin/python" \
    --default-index https://pypi.org/simple numpy==1.26.4 pytest==8.3.5 pyyaml==6.0.2 setuptools==78.1.0
/usr/bin/python3 "$EW_ROOT/projects/W23/P004/deb-root.py" "$install" "$EW_ROOT/assets/P005/debs" swig4.0
ln -sfn ../usr/bin/swig4.0 "$install/bin/swig"
export SWIG_LIB="$install/usr/share/swig4.0"
export PATH="$install/bin:$PATH"
swig -version
"$uv" pip check --python "$install/bin/python"
"$uv" pip freeze --python "$install/bin/python" > "$EW_RUN_DIR/python-dependencies.txt"
git -C "$src" submodule update --init --depth=1 -- vendor/CMSIS
cd "$src"
mkdir -p build
make cf2_defconfig PYTHON="$install/bin/python"
make silentoldconfig PYTHON="$install/bin/python"
make -j3 bindings_python PYTHON="$install/bin/python"
git submodule status --recursive > "$EW_RUN_DIR/submodules.txt"
sha256sum build/_cffirmware*.so > "$EW_RUN_DIR/binary.sha256"
