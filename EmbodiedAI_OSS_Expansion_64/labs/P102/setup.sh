#!/usr/bin/env bash
set -euo pipefail
# 在已有 Ubuntu 22.04 容器中运行 Webots R2025a 便携版，仅使用软件渲染和虚拟显示。
image=${P102_IMAGE:-yuanling-roverlab@sha256:97caaee6e5606e736238d46df2bd0db4c1f54d85b44bb66f299016a08fdcf7b9}
runtime=${P102_WEBOTS_HOME:-$EW_ROOT/envs/P102/R2025a/webots}
container="allworks-p102-${EW_RUN_DIR##*.}"
mode=${1:-env}
test -x "$runtime/webots"
docker image inspect --format '{{.Id}} {{.Architecture}} {{json .RepoDigests}}' "$image" > "$EW_RUN_DIR/image.lock"
source_mount=()
if [[ "$mode" == official || "$mode" == upstream-test ]]; then
    rev=$(git -C "$EW_REPO" rev-parse HEAD)
    source="$EW_ROOT/cache/P102/source-$rev"
    if [[ "$mode" == official ]]; then
        inputs=(projects/objects/floors/protos/{RectangleArena,Floor}.proto \
            projects/objects/solids/protos/SolidBox.proto projects/appearances/protos/{Parquetry,BrushedAluminium}.proto)
        blob_lock=upstream-asset-blobs.txt
    else
        case_name=supervisor_get_position_orientation_pose
        inputs=("tests/api/worlds/$case_name.wbt" "tests/api/controllers/$case_name/$case_name.c" \
            tests/default/protos/{TestSuiteEmitter,TestSuiteSupervisor}.proto \
            tests/default/controllers/test_suite_supervisor/test_suite_supervisor.py tests/lib/{ts_assertion,ts_utils}.h)
        blob_lock=upstream-test-blobs.txt
    fi
    for file in "${inputs[@]}"; do
        blob=$(git -C "$EW_REPO" ls-tree HEAD -- "$file" | awk '{print $3}')
        test "$blob" = "$(git -C "$EW_REPO" hash-object "$source/$file")"
        printf '%s  %s\n' "$blob" "$file"
    done > "$EW_RUN_DIR/$blob_lock"
    source_mount=(-v "$source:/upstream:ro")
fi

# 包装器被中断时仅回收本次运行的 Webots 容器。
cleanup() {
    docker rm -f "$container" >/dev/null 2>&1 || true
}
trap cleanup EXIT
docker run --pull=never --rm --name "$container" --network none --cap-drop ALL \
    --security-opt=no-new-privileges --read-only --tmpfs /tmp:rw,exec,nosuid,size=512m \
    --tmpfs /tmp/.X11-unix:rw,mode=1777,size=2m \
    --cpus 3 --memory 4g --user "$(id -u):$(id -g)" --workdir /out --entrypoint /bin/bash \
    -v "$runtime:/opt/webots:ro" -v "$EW_LAB:/lab:ro" -v "$EW_RUN_DIR:/out:rw" \
    "${source_mount[@]}" "$image" -ec '
      export HOME=/tmp USER=webots USERNAME=webots LIBGL_ALWAYS_SOFTWARE=1 GALLIUM_DRIVER=llvmpipe QT_X11_NO_MITSHM=1
      export PYTHONNOUSERSITE=1 PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/lab
      export XDG_RUNTIME_DIR=/tmp/webots-xdg
      mkdir -m 700 "$XDG_RUNTIME_DIR"
      case "$1" in
          env)
              dpkg-query -W libgl1-mesa-dri xvfb
              /usr/bin/python3 -V
              xvfb-run -a -e /dev/stderr /opt/webots/webots --version
              xvfb-run -a -e /dev/stderr /opt/webots/webots --sysinfo
              exit
              ;;
          official)
              exec bash /lab/official-case.sh
              ;;
          upstream-test)
              exec bash /lab/upstream-case.sh
              ;;
          lab) ;;
          *) exit 2 ;;
      esac
      mkdir /tmp/project
      cp -r /lab/worlds /lab/controllers /tmp/project/
      sha256sum /lab/worlds/wheel_odometry.wbt /lab/demo.py \
          /lab/controllers/wheel_odometry/wheel_odometry.py > /out/inputs.sha256
      xvfb-run -a -e /dev/stderr /opt/webots/webots --batch --mode=fast --no-rendering --stdout --stderr \
          /tmp/project/worlds/wheel_odometry.wbt
      test -s /out/metrics.json && test -s /out/odometry.csv
      cat /out/metrics.json
      printf "\n"
    ' bash "$mode"
