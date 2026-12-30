# P087 E2B 环境和复现

Ubuntu 22.04，Python 3.12，由固定 Git 源码在独立虚拟环境部署 SDK。真实 SDK 和本机 HTTP 协议夹具完成 `POST /v2/sandboxes` 和 `DELETE /sandboxes/allworks-example`，分别解析 201 和 204。日志记录实际请求顺序。夹具无虚拟机运行能力，测试只覆盖控制平面协议。

原版环境配置、连接池、重试和编解码测试 173 项通过。初次运行时没有启用独立命名空间的回环设备，导致客户端连接失败，已在复跑命令中补齐回环和上游测试夹具配置。

官方创建沙箱并执行代码的案例仍待可授权的 E2B API 或真实自托管编排服务，本会话的环境部署只覆盖 SDK。[官方快速入门](https://e2b.dev/docs/quickstart)

```bash
bash projects/W44/P087/verify.sh upstream-test
bash projects/W44/P087/verify.sh contract
```

[依赖锁](../../../runs/W44/P087/20261230T021312Z-env.29b5T8/pip-freeze.txt) · [上游测试日志](../../../runs/W44/P087/20261230T024205Z-upstream-test.W63wrw/stdout.log) · [本地协议证据](../../../runs/W44/P087/20261230T024637Z-contract.KQlIBT/metrics.json)
