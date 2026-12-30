#!/usr/bin/env bash
set -euo pipefail
repo="$EW_REPO"
revision=$(git -C "$repo" rev-parse HEAD)
build="$EW_ROOT/envs/P105/native/$revision"

cmake -S "$repo" -B "$build" \
  -DCMAKE_BUILD_TYPE=Release -DCMAKE_POLICY_VERSION_MINIMUM=3.5 \
  -DBUILD_BULLET3=OFF -DBUILD_BULLET2_DEMOS=ON -DBUILD_OPENGL3_DEMOS=OFF \
  -DBUILD_UNIT_TESTS=ON -DBUILD_EXTRAS=OFF -DBUILD_PYBULLET=OFF \
  -DBUILD_ENET=OFF -DBUILD_CLSOCKET=OFF -DBUILD_EGL=OFF -DUSE_GLUT=OFF \
  -DINSTALL_LIBS=OFF -DINSTALL_CMAKE_FILES=OFF
cmake --build "$build" --parallel 4 --target App_HelloWorld Test_Collision
