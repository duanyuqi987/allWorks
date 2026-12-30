# W43 P079 CUA 部署、桌面截图和自动化验收

Ubuntu 22.04.5 x86_64，Python 3.12.13，固定 checkout 的 `cua-sandbox 0.11.18`，官方 `cua` 和 `cua-cli 0.36.11`，GNU 桌面版 `cua-spacesd 0.27.10`。脚本在用户、进程、挂载和网络独立的命名空间中启动一次性 `Xvfb`。服务只监听 `127.0.0.1:3211`，用执行时生成的凭据建立直连，退出时回收桌面和服务。 [SDK 依赖和一致性](../../../runs/W43/P079/20261230T025726Z-env.hlUeRi/requirements.lock) · [Xvfb 部署](../../../runs/W43/P079/20261230T025212Z-env.TTW2bC/stdout.log) · [桌面服务版本](../../../runs/W43/P079/20261230T025617Z-env.mmeAR7/stdout.log)

`cua-sdk-v0.36.11` 发布标签指向 `865b7e393661365998737dfa4cc25f6c10bf1d64`，`cua-spacesd-v0.27.10` 指向 `fe6b2426e7cccb86ac676335634e139d94c4dd39`。两者的版本分别与课程 checkout 的 SDK 和桌面服务版本一致。可执行文件来自上述发布标签，源码导读和 `cua-sandbox` 安装来自课程 checkout。 [依赖锁](lock.json)

## 复跑

```bash
cd /home/ps/ThirdWorks/allWorks
EW079_UV="$PWD/envs/tools/uv-0.9.28/bin/uv"
"$EW079_UV" venv "$PWD/envs/P079/release-0.36.11" --python /home/ps/anaconda3/envs/lanyue-vla-dev/bin/python
UV_CACHE_DIR="$PWD/cache/P079/uv" UV_LINK_MODE=copy "$EW079_UV" pip install --no-sources \
  --python "$PWD/envs/P079/release-0.36.11/bin/python" \
  -r runs/W43/P079/20261230T025726Z-env.hlUeRi/requirements.lock
mkdir -p envs/P079/desktop assets/P079/cli-0.36.11 assets/P079/spacesd-0.27.10-linux
dpkg-deb -x cache/P079/debs/xvfb_21.1.4-2ubuntu1.7~22.04.16_amd64.deb envs/P079/desktop
tar --no-same-owner -xzf assets/P079/cua-cli-0.36.11-linux-x64.tar.gz -C assets/P079/cli-0.36.11
tar --no-same-owner -xzf assets/P079/spacesd-0.27.10-linux/release.tar.gz \
  -C assets/P079/spacesd-0.27.10-linux cua-spacesd
tools/run-check.sh W43 P079 official 100 -- bash "$PWD/projects/W43/P079/run-local.sh" official
tools/run-check.sh W43 P079 upstream-test 100 -- bash "$PWD/projects/W43/P079/run-local.sh" upstream
tools/run-check.sh W43 P079 contract 60 -- bash "$PWD/projects/W43/P079/run-local.sh" contract
```

## 输入与实测输出

| 项目 | 记录 |
| --- | --- |
| 桌面输入 | 工作区自写桌面提示 `desktop.txt`，由 `xmessage` 显示。分辨率固定为 640×480，第二次抓取前改变 X11 背景。 [输入](../../../assets/P079/desktop.txt) |
| 官方直连截图 | `Sandbox.connect()` 返回原生 Desktop Screenshot RPC 两张 640×480 PNG，分别为 11,006 和 11,166 字节，SHA-256 分别为 `dfc9b861a601dd29a2dc699cc76552f874922d9d36c777934c67b59cf89c868f` 和 `4856ff2f860a737412d4c42639b43ae1d252a167ee219ff8d34b372f23da6364`。截图包含课程窗口。 [运行数据](../../../runs/W43/P079/20261230T025749Z-official.O5ZGnj/result.json) · [截图](../../../runs/W43/P079/20261230T025749Z-official.O5ZGnj/desktop.png) · [修改背景后的截图](../../../runs/W43/P079/20261230T025749Z-official.O5ZGnj/desktop-control.png) |
| 命令和错误回执 | SDK 中 `uname -a` 退出 0，已知失败命令保留标准输出 `W43-P079` 和退出码 7。 [运行日志](../../../runs/W43/P079/20261230T025749Z-official.O5ZGnj/stdout.log) |
| 上游测试 | 60 项通过，耗时 0.18 秒。 [pytest 日志](../../../runs/W43/P079/20261230T025749Z-upstream-test.6eqSox/stdout.log) |
| 自动化补充验证 | 使用静态核心版 `cua-spacesd 0.27.9`，通过真实 Shell RPC 在独立 Xvfb 抓取两张 640×480 PNG，通过 Files RPC 读回并校验两张图的摘要不同。 [自动化结果](../../../runs/W43/P079/20261230T025749Z-contract.PzrZjv/result.json) |

SDK 发布包自带的静态 `cua-spacesd` 首次调用 `ComputerService` 返回 `Unsupported`。安装桌面版 `0.27.10` 后原生截图复跑通过。官方 Linux slim 容器的镜像拉取在 480 秒内未完成。Docker 尝试中的项目临时容器已经清理，完整容器和 VM 用例尚未验收。本报告验收课程允许的本机隔离桌面和 SDK 直连路径。 [静态服务报错](../../../runs/W43/P079/20261230T025319Z-official.4G93SU/stderr.log) · [镜像拉取记录](../../../runs/W43/P079/20261230T024219Z-env.1RsrBA/stdout.log) · [原生服务启动与退出](../../../runs/W43/P079/20261230T025749Z-official.O5ZGnj/spacesd.log)

公开资产的来源、版本和 SHA-256 见依赖锁。Python SDK 和 CLI 为 MIT，桌面服务发布包包含 FSL-1.1-MIT 及第三方声明。Xvfb 的许可条款由 Ubuntu 包内的版权清单提供。 [SDK 发布](https://github.com/trycua/cua/releases/tag/cua-sdk-v0.36.11) · [桌面服务发布](https://github.com/trycua/cua/releases/tag/cua-spacesd-v0.27.10) · [桌面服务第三方声明](../../../assets/P079/spacesd-0.27.10-linux/THIRD_PARTY_NOTICES.md) · [Xvfb 包内版权](../../../envs/P079/desktop/usr/share/doc/xvfb/copyright)
