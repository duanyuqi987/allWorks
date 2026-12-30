#!/usr/bin/env bash
set -euo pipefail
repo="$EW_ROOT/upstream/W24/P006"
revision=$(git -C "$repo" rev-parse HEAD)
workspace="$EW_ROOT/envs/P006/$revision"
variant=${1:-docker}
source="$workspace/source-$variant"
output="$source/build-esp32p4"
if [[ ! -f "$source/CMakeLists.txt" ]]; then
    mkdir -p "$source"
    git -C "$repo" archive "$revision" | tar -x -C "$source"
fi

if [[ "$variant" == docker ]]; then
    image=espressif/idf:v5.5.1
    docker image inspect --format '{{.Id}} {{json .RepoDigests}}' "$image" > "$EW_RUN_DIR/image.txt"
    docker run --rm --network none --cap-drop ALL --security-opt no-new-privileges --cpus 6 \
        --user "$(id -u):$(id -g)" --volume "$source:/work" --workdir /work \
        --env XDG_CACHE_HOME=/work/.cache --env PYTHONDONTWRITEBYTECODE=1 \
        --env GIT_CONFIG_COUNT=1 --env GIT_CONFIG_KEY_0=safe.directory --env GIT_CONFIG_VALUE_0=/opt/esp/idf \
        --entrypoint /bin/bash "$image" -euc '
          . "$IDF_PATH/export.sh"
          idf.py --version
          idf.py -B build-esp32p4 -D IDF_TARGET=esp32p4 build
        '
elif [[ "$variant" == host ]]; then
    export IDF_PATH="$EW_ROOT/cache/P006/esp-idf-v5.5.1"
    export IDF_TOOLS_PATH="$EW_ROOT/envs/P006/idf-tools"
    export IDF_PYTHON_ENV_PATH="$IDF_TOOLS_PATH/python_env/idf5.5_py3.10_env"
    export ESP_ROM_ELF_DIR="$IDF_TOOLS_PATH/tools/esp-rom-elfs/20241011/"
    compiler="$IDF_TOOLS_PATH/tools/riscv32-esp-elf/esp-14.2.0_20241119/riscv32-esp-elf/bin"
    export PATH="$IDF_PYTHON_ENV_PATH/bin:$compiler:$IDF_TOOLS_PATH/tools/ninja/1.12.1:$PATH"
    export XDG_CACHE_HOME="$workspace/cache" PYTHONDONTWRITEBYTECODE=1
    riscv32-esp-elf-gcc --version > "$EW_RUN_DIR/compiler.txt"
    "$IDF_PYTHON_ENV_PATH/bin/python" "$IDF_PATH/tools/idf.py" --version
    cd "$source"
    "$IDF_PYTHON_ENV_PATH/bin/python" "$IDF_PATH/tools/idf.py" -B build-esp32p4 -D IDF_TARGET=esp32p4 build
else
    exit 2
fi

/usr/bin/python3 "$EW_ROOT/projects/W24/P006/check-firmware.py" "$source" "$output"
