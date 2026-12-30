cmake_minimum_required(VERSION 3.10)
project(BulletCollisionCourse LANGUAGES C CXX)

file(STRINGS "${BULLET_PHYSICS_SOURCE_DIR}/VERSION" BULLET_VERSION LIMIT_COUNT 1)
set(BUILD_SHARED_LIBS OFF)
set(INSTALL_LIBS OFF)
enable_testing()

# 仅调用上游 LinearMath、GoogleTest 与 Test_Collision 的原始构建文件。
add_subdirectory("${BULLET_PHYSICS_SOURCE_DIR}/src/LinearMath" LinearMath)
add_subdirectory("${BULLET_PHYSICS_SOURCE_DIR}/test/gtest-1.7.0" gtest)
add_subdirectory("${BULLET_PHYSICS_SOURCE_DIR}/test/collision" collision)
