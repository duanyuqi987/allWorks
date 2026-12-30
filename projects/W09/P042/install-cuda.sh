#!/usr/bin/env bash
set -euo pipefail
parent="$EW_ROOT/envs/P042"
cuda="$parent/cuda-12.8.1"
archives="$EW_ROOT/cache/P042/cuda-download"

# 使用 NVIDIA redistrib_12.8.1.json 中的三个发行包，不修改宿主 CUDA。
(
    cd "$archives"
    sha256sum --check <<'EOF'
9961b3484b6b71314063709a4f9529654f96782ad39e72bf1e00f070db8210d3  cuda_nvcc-linux-x86_64-12.8.93-archive.tar.xz
8d566b5fe745c46842dc16945cf36686227536decd2302c372be86da37faca68  cuda_cudart-linux-x86_64-12.8.90-archive.tar.xz
0740e9e01e4f15e17c5ab8d68bba4f8ec0eb6b84edccba4ac45112d2d2174e4b  cuda_cccl-linux-x86_64-12.8.90-archive.tar.xz
EOF
)

if [[ ! -x "$cuda/bin/nvcc" ]]; then
    staging=$(mktemp -d "$parent/.cuda-12.8.1.XXXXXX")
    for file in "$archives"/cuda_{nvcc,cudart,cccl}-linux-x86_64-12.8.*-archive.tar.xz; do
        tar --extract --xz --no-same-owner --no-same-permissions --strip-components=1 \
            --file "$file" --directory "$staging"
    done
    if [[ -d "$staging/lib" && ! -e "$staging/lib64" ]]; then
        ln -s lib "$staging/lib64"
    fi
    [[ -x "$staging/bin/nvcc" && -f "$staging/include/cuda_runtime.h" ]]
    mv -T --no-clobber -- "$staging" "$cuda"
fi

"$cuda/bin/nvcc" --version
"$cuda/bin/nvcc" --list-gpu-code | rg -x sm_120
