#!/usr/bin/env bash
set -euo pipefail
# 以当前源码和本机 Eigen 直接链接上游多项式实现。
src="$EW_REPO/fast_planner/poly_traj"

cd "$EW_RUN_DIR"
mkdir -p compat/poly_traj
official="$src/include/poly_traj/polynomial_traj.h"
# Eigen 3.4 要求矩阵的两个标量下标使用整数。
sed -e 's/for (double i = 3; i < order;/for (int i = 3; i < order;/'     -e 's/for (double j = 3; j < order;/for (int j = 3; j < order;/'     "$official" > compat/poly_traj/polynomial_traj.h
diff -u "$official" compat/poly_traj/polynomial_traj.h > eigen34.patch || diff_status=$?
test "${diff_status:-0}" -eq 1
g++ -std=c++17 -O1 -I/usr/include/eigen3 -I"$PWD/compat" \
    "$EW_ROOT/projects/W28/P014/poly-host.cpp" "$src/src/polynomial_traj.cpp" -o poly-host
sha256sum "$src/src/polynomial_traj.cpp" "$official" eigen34.patch poly-host > inputs.sha256
./poly-host
