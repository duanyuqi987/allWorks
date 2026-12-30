# P149 OpenSCAD MCP 源码分析

固定提交 `494bccf8d6ed0d3e01526a0c294099993e22f805`。入口在 `openscad_mcp.server`，stdio 模式把参数或 SCAD 源码交给 `ModelService`。服务将每次成功生成的源文件、STL 和预览写到独立 revision 目录。底层 `OpenSCAD` 调用本机 CLI 编译几何，发布结果前核对输出文件。 [工具注册](https://github.com/jhacksman/OpenSCAD-MCP-Server/blob/494bccf8d6ed0d3e01526a0c294099993e22f805/src/openscad_mcp/server.py)

Ubuntu 22.04 的 OpenSCAD 2021.01、Xvfb 和依赖来自 Ubuntu 发行包，下载文件按签名索引中的 SHA-256 验证，解压在项目私有目录。Python 3.12 使用本项目的 MCP 1.29.1 和 FastAPI 0.141.1 覆盖环境。原始测试继承了本机代理选项，导致回环 HTTP 客户端尝试使用 SOCKS。复跑入口只为该测试进程清除代理变量。 [环境和 CLI](../../runs/W63/P149/20261230T070804Z-build.bbc463/stdout.log)
