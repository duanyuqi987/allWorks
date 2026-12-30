#!/usr/bin/env bash
set -euo pipefail
: "${EW_ROOT:?}" "${EW_RUN_DIR:?}"
checked="$EW_ROOT/upstream/W11/P045"
commit=$(git -C "$checked" rev-parse HEAD)
env="$EW_ROOT/envs/P045/$commit"
src="$env/source"
export PKG_CONFIG_PATH="/usr/lib/x86_64-linux-gnu/pkgconfig"
export LD_LIBRARY_PATH="/opt/ros/humble/lib"
mkdir -p "$src"
if [[ ! -f "$src/CMakeLists.txt" ]]; then
    git -C "$checked" archive "$commit" | tar -x -C "$src"
fi
if [[ "${1:-}" == compat ]]; then
    # Preserve pre-C++17 bool increment semantics in the isolated source copy.
    git -C "$checked" show "$commit:src/LoopClosing.cc" > "$EW_RUN_DIR/LoopClosing.original.cc"
    /usr/bin/python3 - "$EW_RUN_DIR/LoopClosing.original.cc" "$src/src/LoopClosing.cc" <<'PY'
from pathlib import Path
import sys

baseline, target = map(Path, sys.argv[1:])
source = baseline.read_text()
assert source.count("mnFullBAIdx++;") == 3
target.write_text(source.replace("mnFullBAIdx++;", "mnFullBAIdx = true;"))
PY
    diff -u "$EW_RUN_DIR/LoopClosing.original.cc" "$src/src/LoopClosing.cc" \
        > "$EW_RUN_DIR/compiler-compat.diff" || [[ $? == 1 ]]
fi
args=(-DCMAKE_POLICY_VERSION_MINIMUM=3.5 -DCMAKE_BUILD_TYPE=Release
      -DCMAKE_C_COMPILER=/usr/bin/gcc -DCMAKE_CXX_COMPILER=/usr/bin/g++
      -DCMAKE_CXX_STANDARD=17 -DCMAKE_CXX_STANDARD_REQUIRED=ON -DCMAKE_CXX_EXTENSIONS=OFF
      -DOpenCV_DIR=/usr/lib/x86_64-linux-gnu/cmake/opencv4)
for dep in DBoW2 g2o; do
    /usr/bin/cmake -S "$src/Thirdparty/$dep" -B "$env/$dep" "${args[@]}"
    /usr/bin/cmake --build "$env/$dep" --parallel 4
done
/usr/bin/cmake -S "$src" -B "$env/build" "${args[@]}" \
    -DPangolin_DIR=/opt/ros/humble/lib/cmake/Pangolin
/usr/bin/cmake --build "$env/build" --target rgbd_tum mono_euroc --parallel 4
if [[ ! -s "$env/ORBvoc.txt" ]]; then
    tar -xOf "$checked/Vocabulary/ORBvoc.txt.tar.gz" ORBvoc.txt > "$EW_RUN_DIR/ORBvoc.txt"
    mv -T --no-clobber "$EW_RUN_DIR/ORBvoc.txt" "$env/ORBvoc.txt"
fi
/usr/bin/cmake --version | head -1
/usr/bin/g++ --version | head -1
/usr/bin/pkg-config --modversion opencv4 eigen3 glew
sha256sum "$env/ORBvoc.txt" | tee "$EW_RUN_DIR/inputs.sha256"
env -u LD_PRELOAD ldd "$src/Examples/RGB-D/rgbd_tum" > "$EW_RUN_DIR/ldd.txt"
if rg -q 'not found' "$EW_RUN_DIR/ldd.txt"; then
    printf 'executable has unresolved libraries\n' >&2
    exit 1
fi
