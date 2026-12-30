#!/usr/bin/env bash
set -euo pipefail
root=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/../../.." && pwd -P)
phase=${1:-official}
case "$phase" in
    env|build|official|upstream-test|contract) ;;
    *) exit 2 ;;
esac

bash "$root/tools/run-check.sh" W12 P048 "$phase" 1500 -- bash -euc '
    cuda=${NV_CUDA_HOME:-/usr/local/cuda-13.0}
    export PATH="$cuda/bin:$PATH"
    export LD_LIBRARY_PATH="$cuda/lib64${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
    build="$EW_ROOT/envs/P048/build-sm120"
    tests="$build/nvblox/tests"
    cd "$EW_RUN_DIR"
    case "$1" in
      env)
        nvidia-smi --query-gpu=name,driver_version,compute_cap,memory.total --format=csv,noheader
        nvcc --version
        cmake --version
        test -x "$tests/test_tsdf_integrator"
        sha256sum "$tests/test_tsdf_integrator" > "$EW_RUN_DIR/binaries.sha256"
        ;;
      build)
        sqlite="$EW_ROOT/cache/P048/sqlite-amalgamation-3500400"
        if [[ ! -s "$sqlite/sqlite3.c" ]]; then
          archive="$sqlite.zip"
          mkdir -p "$(dirname -- "$archive")"
          if [[ ! -s "$archive" ]]; then
            curl --fail --location --proto "=https" --max-time 120 \
                https://www.sqlite.org/2025/sqlite-amalgamation-3500400.zip -o "$archive.part"
            printf "%s  %s\n" 440abd85c5ee3297dd388ade51fec0cc "$archive.part" | md5sum -c -
            mv -T --no-clobber "$archive.part" "$archive"
          fi
          printf "%s  %s\n" 440abd85c5ee3297dd388ade51fec0cc "$archive" | md5sum -c -
          unzip -nq "$archive" -d "$(dirname -- "$archive")"
        fi
        cmake -S "$EW_REPO" -B "$build" -DFETCHCONTENT_SOURCE_DIR_EXT_SQLITE3="$sqlite" \
            -DCMAKE_POLICY_VERSION_MINIMUM=3.5 -DCMAKE_BUILD_TYPE=Release -DCMAKE_CUDA_ARCHITECTURES=120 \
            -DCMAKE_CUDA_COMPILER="$cuda/bin/nvcc" -DBUILD_PYTORCH_WRAPPER=OFF -DBUILD_RENDERER=OFF \
            -DBUILD_BENCHMARKS=OFF -DBUILD_TESTING=ON
        cmake --build "$build" --parallel 6
        ;;
      official)
        "$tests/test_tsdf_integrator" --gtest_filter="*SphereSceneTest:*ReconstructPlane" \
            --gtest_output="xml:$EW_RUN_DIR/tsdf.xml"
        ;;
      upstream-test)
        "$tests/test_mapper" --gtest_output="xml:$EW_RUN_DIR/mapper.xml"
        ;;
      contract)
        "$tests/test_tsdf_integrator" --gtest_filter="*InvalidDepthHandling" \
            --gtest_output="xml:$EW_RUN_DIR/invalid-depth.xml"
        /usr/bin/python3 "$EW_ROOT/projects/W12/P048/read-tsdf-results.py" "$EW_RUN_DIR/invalid-depth.xml"
        ;;
    esac
' bash "$phase"
