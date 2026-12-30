# P105 bulletphysics/bullet3 验收

W51，原记录 A10，仓库数字 ID 1605598。
固定 Git 提交 d3afe76132fc76b0f9b2359cbaef47a3766e7fbb。稀疏检出。本地 160 个文件，固定 Git 树 7603 个路径。

| 阶段 | 状态 | 证据 |
| --- | --- | --- |
| 源码检出 | 通过 | [上游身份](https://api.github.com/repos/bulletphysics/bullet3) |
| 环境 | 通过 | [exit-code.txt](../../runs/W51/P105/20261230T063219Z-env.Dpuj1K/exit-code.txt) · [argv.sh](../../runs/W51/P105/20261230T063219Z-env.Dpuj1K/argv.sh) · [stdout.log](../../runs/W51/P105/20261230T063219Z-env.Dpuj1K/stdout.log) |
| 源码分析 | 通过 | [SOURCE_MAP.md](../../analysis/P105/SOURCE_MAP.md) · [source_scope.txt](../../analysis/P105/source_scope.txt) |
| 离线实验 | 通过 | [exit-code.txt](../../runs/W51/P105/20261230T063219Z-offline.CiYBC1/exit-code.txt) · [argv.sh](../../runs/W51/P105/20261230T063219Z-offline.CiYBC1/argv.sh) · [stdout.log](../../runs/W51/P105/20261230T063219Z-offline.CiYBC1/stdout.log) |
| 官方案例 | 通过 | [exit-code.txt](../../runs/W51/P105/20261230T063233Z-official.CDBWLf/exit-code.txt) · [argv.sh](../../runs/W51/P105/20261230T063233Z-official.CDBWLf/argv.sh) · [stdout.log](../../runs/W51/P105/20261230T063233Z-official.CDBWLf/stdout.log) · [stderr.log](../../runs/W51/P105/20261230T063233Z-official.CDBWLf/stderr.log) · [metrics.json](../../runs/W51/P105/20261230T063233Z-official.CDBWLf/metrics.json) · [exit-code.txt](../../runs/W51/P105/20261230T063233Z-official.FSyjPv/exit-code.txt) · [argv.sh](../../runs/W51/P105/20261230T063233Z-official.FSyjPv/argv.sh) · [stdout.log](../../runs/W51/P105/20261230T063233Z-official.FSyjPv/stdout.log) · [stderr.log](../../runs/W51/P105/20261230T063233Z-official.FSyjPv/stderr.log) |
| 上游测试 | 受阻 | [exit-code.txt](../../runs/W51/P105/20261230T063219Z-build.H0v3lI/exit-code.txt) · [argv.sh](../../runs/W51/P105/20261230T063219Z-build.H0v3lI/argv.sh) · [stderr.log](../../runs/W51/P105/20261230T063219Z-build.H0v3lI/stderr.log) |
| 课程自动化 | 通过 | [exit-code.txt](../../runs/W51/P105/20261230T063219Z-contract.RbFOK7/exit-code.txt) · [argv.sh](../../runs/W51/P105/20261230T063219Z-contract.RbFOK7/argv.sh) · [stderr.log](../../runs/W51/P105/20261230T063219Z-contract.RbFOK7/stderr.log) |

[README.md](README.md) · [SOURCE_MAP.md](SOURCE_MAP.md) · [ENV.md](ENV.md) · [EXPERIMENT.md](EXPERIMENT.md) · [LICENSE_REVIEW.md](LICENSE_REVIEW.md) · [source_scope.txt](source_scope.txt)

PyBullet 3.2.7 官方 Jacobian 示例和合成 DIRECT 球面接触、单轴关节通过。静止法向力 9.81 N，越界查询被拒绝。固定 master 的 C++ 构建缺少稀疏范围之外的源码，上游碰撞测试暂受阻。

- C++ 配置缺少 VERSION、BulletConfig.cmake.in、src、test 和 examples/CMakeLists.txt；已保留失败退出码和日志。
