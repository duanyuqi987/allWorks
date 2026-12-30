#!/usr/bin/env bash
set -euo pipefail
revision=$(git -C "$EW_REPO" rev-parse HEAD)
source="$EW_ROOT/envs/P042/$revision/source"
python="$EW_ROOT/envs/P042/venv/bin/python"

# 官方脚本会写日志和生成文件，运行副本取自固定 Git 提交。
if [[ ! -f "$source/run_demo.py" ]]; then
    mkdir -p "$source"
    git -C "$EW_REPO" archive "$revision" | tar -x -C "$source"
fi
if [[ ! -e "$source/weights" && ! -L "$source/weights" ]]; then
    ln -s "$EW_ROOT/assets/P042/weights" "$source/weights"
fi
if [[ ! -e "$source/demo_data" && ! -L "$source/demo_data" ]]; then
    ln -s "$EW_ROOT/assets/P042/mustard0-short" "$source/demo_data"
fi

# 模型驱动模式只需要 mycpp 的 CPU 姿态聚类库。
pybind_cmake=$("$python" -m pybind11 --cmakedir)
cmake -S "$source/mycpp" -B "$source/mycpp/build" \
    -DCMAKE_BUILD_TYPE=Release -DPYBIND11_FINDPYTHON=ON \
    -DPython_EXECUTABLE="$python" -Dpybind11_DIR="$pybind_cmake"
cmake --build "$source/mycpp/build" --parallel 4
