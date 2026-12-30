# P105 bulletphysics/bullet3 上游源码入口

固定提交 `d3afe76132fc76b0f9b2359cbaef47a3766e7fbb`，本次读取了 160 个实际检出文件。
Python 解析通过 1 个，失败 0 个。使用 Python 3.12.13。
本节是静态检查。执行官方案例、构建扩展和运行上游测试均以对应阶段的实测为准。

## 构建与环境清单

- [CMakeLists.txt](https://github.com/bulletphysics/bullet3/blob/d3afe76132fc76b0f9b2359cbaef47a3766e7fbb/CMakeLists.txt)
- [examples/HelloWorld/CMakeLists.txt](https://github.com/bulletphysics/bullet3/blob/d3afe76132fc76b0f9b2359cbaef47a3766e7fbb/examples/HelloWorld/CMakeLists.txt)
- [examples/SharedMemory/CMakeLists.txt](https://github.com/bulletphysics/bullet3/blob/d3afe76132fc76b0f9b2359cbaef47a3766e7fbb/examples/SharedMemory/CMakeLists.txt)

## 上游样例候选

- [examples/HelloWorld/HelloWorld.cpp](https://github.com/bulletphysics/bullet3/blob/d3afe76132fc76b0f9b2359cbaef47a3766e7fbb/examples/HelloWorld/HelloWorld.cpp)
- [examples/SharedMemory/GraphicsClientExample.cpp](https://github.com/bulletphysics/bullet3/blob/d3afe76132fc76b0f9b2359cbaef47a3766e7fbb/examples/SharedMemory/GraphicsClientExample.cpp)
- [examples/SharedMemory/GraphicsServerExample.cpp](https://github.com/bulletphysics/bullet3/blob/d3afe76132fc76b0f9b2359cbaef47a3766e7fbb/examples/SharedMemory/GraphicsServerExample.cpp)
- [examples/SharedMemory/IKTrajectoryHelper.cpp](https://github.com/bulletphysics/bullet3/blob/d3afe76132fc76b0f9b2359cbaef47a3766e7fbb/examples/SharedMemory/IKTrajectoryHelper.cpp)
- [examples/SharedMemory/InProcessMemory.cpp](https://github.com/bulletphysics/bullet3/blob/d3afe76132fc76b0f9b2359cbaef47a3766e7fbb/examples/SharedMemory/InProcessMemory.cpp)
- [examples/SharedMemory/PhysicsClient.cpp](https://github.com/bulletphysics/bullet3/blob/d3afe76132fc76b0f9b2359cbaef47a3766e7fbb/examples/SharedMemory/PhysicsClient.cpp)
- [examples/SharedMemory/PhysicsClientC_API.cpp](https://github.com/bulletphysics/bullet3/blob/d3afe76132fc76b0f9b2359cbaef47a3766e7fbb/examples/SharedMemory/PhysicsClientC_API.cpp)
- [examples/SharedMemory/PhysicsClientExample.cpp](https://github.com/bulletphysics/bullet3/blob/d3afe76132fc76b0f9b2359cbaef47a3766e7fbb/examples/SharedMemory/PhysicsClientExample.cpp)
- [examples/SharedMemory/PhysicsClientGRPC.cpp](https://github.com/bulletphysics/bullet3/blob/d3afe76132fc76b0f9b2359cbaef47a3766e7fbb/examples/SharedMemory/PhysicsClientGRPC.cpp)
- [examples/SharedMemory/PhysicsClientGRPC_C_API.cpp](https://github.com/bulletphysics/bullet3/blob/d3afe76132fc76b0f9b2359cbaef47a3766e7fbb/examples/SharedMemory/PhysicsClientGRPC_C_API.cpp)
- [examples/SharedMemory/PhysicsClientSharedMemory.cpp](https://github.com/bulletphysics/bullet3/blob/d3afe76132fc76b0f9b2359cbaef47a3766e7fbb/examples/SharedMemory/PhysicsClientSharedMemory.cpp)
- [examples/SharedMemory/PhysicsClientSharedMemory2.cpp](https://github.com/bulletphysics/bullet3/blob/d3afe76132fc76b0f9b2359cbaef47a3766e7fbb/examples/SharedMemory/PhysicsClientSharedMemory2.cpp)

## 上游测试候选

当前检出范围内未发现。
