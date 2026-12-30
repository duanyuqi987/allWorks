# P128 leggedrobotics/ocs2 上游源码入口

固定提交 `26386754b8bf31ab78b503971d0cbf4fdbcd7cb4`，本次读取了 160 个实际检出文件。
Python 解析通过 1 个，失败 0 个。使用 Python 3.12.13。
本节是静态检查。执行官方案例、构建扩展和运行上游测试均以对应阶段的实测为准。

## 构建与环境清单

- [ocs2/CMakeLists.txt](https://github.com/leggedrobotics/ocs2/blob/26386754b8bf31ab78b503971d0cbf4fdbcd7cb4/ocs2/CMakeLists.txt)
- [ocs2/package.xml](https://github.com/leggedrobotics/ocs2/blob/26386754b8bf31ab78b503971d0cbf4fdbcd7cb4/ocs2/package.xml)
- [ocs2_core/CMakeLists.txt](https://github.com/leggedrobotics/ocs2/blob/26386754b8bf31ab78b503971d0cbf4fdbcd7cb4/ocs2_core/CMakeLists.txt)
- [ocs2_core/package.xml](https://github.com/leggedrobotics/ocs2/blob/26386754b8bf31ab78b503971d0cbf4fdbcd7cb4/ocs2_core/package.xml)
- [ocs2_ddp/CMakeLists.txt](https://github.com/leggedrobotics/ocs2/blob/26386754b8bf31ab78b503971d0cbf4fdbcd7cb4/ocs2_ddp/CMakeLists.txt)
- [ocs2_ddp/package.xml](https://github.com/leggedrobotics/ocs2/blob/26386754b8bf31ab78b503971d0cbf4fdbcd7cb4/ocs2_ddp/package.xml)
- [ocs2_doc/CMakeLists.txt](https://github.com/leggedrobotics/ocs2/blob/26386754b8bf31ab78b503971d0cbf4fdbcd7cb4/ocs2_doc/CMakeLists.txt)
- [ocs2_doc/package.xml](https://github.com/leggedrobotics/ocs2/blob/26386754b8bf31ab78b503971d0cbf4fdbcd7cb4/ocs2_doc/package.xml)
- [ocs2_frank_wolfe/CMakeLists.txt](https://github.com/leggedrobotics/ocs2/blob/26386754b8bf31ab78b503971d0cbf4fdbcd7cb4/ocs2_frank_wolfe/CMakeLists.txt)
- [ocs2_frank_wolfe/package.xml](https://github.com/leggedrobotics/ocs2/blob/26386754b8bf31ab78b503971d0cbf4fdbcd7cb4/ocs2_frank_wolfe/package.xml)
- [ocs2_ipm/CMakeLists.txt](https://github.com/leggedrobotics/ocs2/blob/26386754b8bf31ab78b503971d0cbf4fdbcd7cb4/ocs2_ipm/CMakeLists.txt)
- [ocs2_ipm/package.xml](https://github.com/leggedrobotics/ocs2/blob/26386754b8bf31ab78b503971d0cbf4fdbcd7cb4/ocs2_ipm/package.xml)
- [ocs2_mpc/CMakeLists.txt](https://github.com/leggedrobotics/ocs2/blob/26386754b8bf31ab78b503971d0cbf4fdbcd7cb4/ocs2_mpc/CMakeLists.txt)
- [ocs2_mpc/package.xml](https://github.com/leggedrobotics/ocs2/blob/26386754b8bf31ab78b503971d0cbf4fdbcd7cb4/ocs2_mpc/package.xml)

## 上游样例候选

当前检出范围内未发现。

## 上游测试候选

- [ocs2_core/test/testPrecomputation.cpp](https://github.com/leggedrobotics/ocs2/blob/26386754b8bf31ab78b503971d0cbf4fdbcd7cb4/ocs2_core/test/testPrecomputation.cpp)
- [ocs2_core/test/testTypes.cpp](https://github.com/leggedrobotics/ocs2/blob/26386754b8bf31ab78b503971d0cbf4fdbcd7cb4/ocs2_core/test/testTypes.cpp)
- [ocs2_ddp/test/CircularKinematicsTest.cpp](https://github.com/leggedrobotics/ocs2/blob/26386754b8bf31ab78b503971d0cbf4fdbcd7cb4/ocs2_ddp/test/CircularKinematicsTest.cpp)
- [ocs2_ddp/test/CorrectnessTest.cpp](https://github.com/leggedrobotics/ocs2/blob/26386754b8bf31ab78b503971d0cbf4fdbcd7cb4/ocs2_ddp/test/CorrectnessTest.cpp)
- [ocs2_ddp/test/Exp0Test.cpp](https://github.com/leggedrobotics/ocs2/blob/26386754b8bf31ab78b503971d0cbf4fdbcd7cb4/ocs2_ddp/test/Exp0Test.cpp)
- [ocs2_ddp/test/Exp1Test.cpp](https://github.com/leggedrobotics/ocs2/blob/26386754b8bf31ab78b503971d0cbf4fdbcd7cb4/ocs2_ddp/test/Exp1Test.cpp)
- [ocs2_ddp/test/HybridSlqTest.cpp](https://github.com/leggedrobotics/ocs2/blob/26386754b8bf31ab78b503971d0cbf4fdbcd7cb4/ocs2_ddp/test/HybridSlqTest.cpp)
- [ocs2_ddp/test/RiccatiTest.cpp](https://github.com/leggedrobotics/ocs2/blob/26386754b8bf31ab78b503971d0cbf4fdbcd7cb4/ocs2_ddp/test/RiccatiTest.cpp)
- [ocs2_ddp/test/testContinuousTimeLqr.cpp](https://github.com/leggedrobotics/ocs2/blob/26386754b8bf31ab78b503971d0cbf4fdbcd7cb4/ocs2_ddp/test/testContinuousTimeLqr.cpp)
- [ocs2_ddp/test/testDdpHelperFunction.cpp](https://github.com/leggedrobotics/ocs2/blob/26386754b8bf31ab78b503971d0cbf4fdbcd7cb4/ocs2_ddp/test/testDdpHelperFunction.cpp)
- [ocs2_ddp/test/testReachingTask.cpp](https://github.com/leggedrobotics/ocs2/blob/26386754b8bf31ab78b503971d0cbf4fdbcd7cb4/ocs2_ddp/test/testReachingTask.cpp)
