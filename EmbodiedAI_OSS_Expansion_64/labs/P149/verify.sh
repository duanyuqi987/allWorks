#!/usr/bin/env bash
set -euo pipefail
root=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/../.." && pwd -P)
phase=${1:-official}
case "$phase" in offline|official|upstream-test|contract) ;; *) exit 2 ;; esac
bash "$root/scripts/run-check.sh" P149 "$phase" 180 -- env \
  -u ALL_PROXY -u all_proxy -u HTTP_PROXY -u http_proxy -u HTTPS_PROXY -u https_proxy bash -euc '
    py="$EW_BASE_ROOT/envs/P018/c2ff1f113b711af15cf85e6fcec1de00c304a6e4/bin/python"
    sysroot="$EW_ROOT/envs/P149/ubuntu"
    export PATH="$sysroot/usr/bin:$PATH"
    export LD_LIBRARY_PATH="$sysroot/usr/lib:$sysroot/usr/lib/x86_64-linux-gnu"
    export PYTHONPATH="$EW_ROOT/envs/P149/release-overlay:$EW_REPO/src"
    export LIBGL_ALWAYS_SOFTWARE=1 OPENSCAD_EXECUTABLE="$sysroot/usr/bin/openscad"
    cd "$EW_REPO"
    case "$1" in
      offline)
        "$py" -m pytest -q --import-mode=importlib -p no:cacheprovider tests/test_geometry.py
        ;;
      upstream-test)
        xvfb-run -a -s "-screen 0 1024x768x24 -nolisten tcp" \
          "$py" -m pytest -q -p no:cacheprovider --junitxml="$EW_RUN_DIR/openscad.xml" tests
        ;;
      official|contract)
        xvfb-run -a -s "-screen 0 1024x768x24 -nolisten tcp" \
          "$py" "$EW_BASE_ROOT/tools/probe-mcp-stdio.py" --required create_model_from_scad \
          --call create_model_from_scad \
          --arguments "{\"scad_code\":\"cube([2,3,4]);\",\"description\":\"Course cuboid\"}" \
          -- "$py" -m openscad_mcp.server --output-dir "$EW_RUN_DIR/models" --openscad "$OPENSCAD_EXECUTABLE"
        if [[ "$1" == contract ]]; then "$py" "$EW_LAB/cuboid-check.py"; fi
        ;;
    esac
  ' bash "$phase"
