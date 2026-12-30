# P144 omni-mcp/isaac-sim-mcp 上游源码入口

固定提交 `949c4886be6e9091ceac8be4272207471b2d3d80`，本次读取了 18 个实际检出文件。
Python 解析通过 12 个，失败 0 个。使用 Python 3.12.13。
本节是静态检查。执行官方案例、构建扩展和运行上游测试均以对应阶段的实测为准。

## 构建与环境清单

当前检出范围内未发现。

## 上游样例候选

- [isaac.sim.mcp_extension/examples/franka.py](https://github.com/omni-mcp/isaac-sim-mcp/blob/949c4886be6e9091ceac8be4272207471b2d3d80/isaac.sim.mcp_extension/examples/franka.py)
- [isaac.sim.mcp_extension/examples/franka_grid.py](https://github.com/omni-mcp/isaac-sim-mcp/blob/949c4886be6e9091ceac8be4272207471b2d3d80/isaac.sim.mcp_extension/examples/franka_grid.py)
- [isaac.sim.mcp_extension/examples/g1.py](https://github.com/omni-mcp/isaac-sim-mcp/blob/949c4886be6e9091ceac8be4272207471b2d3d80/isaac.sim.mcp_extension/examples/g1.py)
- [isaac.sim.mcp_extension/examples/go1.py](https://github.com/omni-mcp/isaac-sim-mcp/blob/949c4886be6e9091ceac8be4272207471b2d3d80/isaac.sim.mcp_extension/examples/go1.py)

## 上游测试候选

当前检出范围内未发现。

## 主要 Python 文件与入口符号

- [add_license_headers.py](https://github.com/omni-mcp/isaac-sim-mcp/blob/949c4886be6e9091ceac8be4272207471b2d3d80/add_license_headers.py) · `has_license`、`process_file`、`process_directory`
- [isaac_mcp/server.py](https://github.com/omni-mcp/isaac-sim-mcp/blob/949c4886be6e9091ceac8be4272207471b2d3d80/isaac_mcp/server.py) · `IsaacConnection`、`server_lifespan`、`get_isaac_connection`、`get_scene_info`、`create_physics_scene`、`create_robot`
- [isaac.sim.mcp_extension/isaac_sim_mcp_extension/extension.py](https://github.com/omni-mcp/isaac-sim-mcp/blob/949c4886be6e9091ceac8be4272207471b2d3d80/isaac.sim.mcp_extension/isaac_sim_mcp_extension/extension.py) · `MCPExtension`
- [isaac.sim.mcp_extension/isaac_sim_mcp_extension/gen3d.py](https://github.com/omni-mcp/isaac-sim-mcp/blob/949c4886be6e9091ceac8be4272207471b2d3d80/isaac.sim.mcp_extension/isaac_sim_mcp_extension/gen3d.py) · `Beaver3d`、`main`、`test_async`、`test`
- [isaac.sim.mcp_extension/isaac_sim_mcp_extension/usd.py](https://github.com/omni-mcp/isaac-sim-mcp/blob/949c4886be6e9091ceac8be4272207471b2d3d80/isaac.sim.mcp_extension/isaac_sim_mcp_extension/usd.py) · `USDLoader`、`USDSearch3d`
