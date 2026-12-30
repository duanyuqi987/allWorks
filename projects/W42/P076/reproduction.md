# W42 P076 Browser Use 部署、复现和验证

固定提交 `fb2d8d0d31b2ad1203c291c9f304a53e833d360f`。Ubuntu 22.04.5 x86_64，Python 3.12.13，Browser Use 1.0.12，browser-harness 0.1.16，Chromium Headless Shell 161.0.8219.4。Python 依赖从固定 checkout 安装，通过 `uv` 建立项目独立虚拟环境。 [环境记录](../../../runs/W42/P076/20261230T023459Z-env.FLhxbm/stdout.log) · [依赖清单](../../../runs/W42/P076/20261230T023459Z-env.FLhxbm/requirements.lock)

## 复跑

```bash
cd /home/ps/ThirdWorks/allWorks
EW076_UV="$PWD/envs/tools/uv-0.9.28/bin/uv"
"$EW076_UV" venv "$PWD/envs/P076/venv" --python /home/ps/anaconda3/envs/lanyue-vla-dev/bin/python
UV_CACHE_DIR="$PWD/cache/P076/uv" UV_LINK_MODE=copy "$EW076_UV" pip install \
  --python "$PWD/envs/P076/venv/bin/python" \
  -r runs/W42/P076/20261230T023459Z-env.FLhxbm/requirements.lock
tools/run-check.sh W42 P076 official 150 -- bash "$PWD/projects/W42/P076/run-local.sh" official
tools/run-check.sh W42 P076 upstream-test 180 -- bash "$PWD/projects/W42/P076/run-local.sh" upstream
tools/run-check.sh W42 P076 contract 90 -- bash "$PWD/projects/W42/P076/run-local.sh" contract
```

## 输入和结果

| 项目 | 输入／结果 |
| --- | --- |
| 浏览器 | 复用 Playwright 公开分发的 Chromium Headless Shell 构建 1260。二进制 SHA-256 `f97d08df3502f909fdcaec1d608ae12b3e0e9b461aa9414e6335a43aa1c764ad`。Chromium 以 BSD 条款为主并包含第三方组件声明。 [Chromium 许可](https://chromium.googlesource.com/chromium/src/+/main/LICENSE) |
| 页面 | 本项目自写静态页面，无外部素材。原始文件 SHA-256 `e68091049a006d4c7066cb5dc445dc1038edb1cd1eaf592518d6479a883fff6c`。负对照仅移除确认按钮的事件赋值。 [fixture.html](../../../assets/P076/fixture.html) |
| 官方入口的本地复现 | 使用 README 中的 `Agent` 与 `Browser('chromium')` 入口，并用上游测试使用的 `FunctionModel` 提供两轮固定工具消息。真实 CDP 操作后，正例 `idle → confirmed`，负对照 `idle → idle`。两次任务均以两步完成。 [结果 JSON](../../../runs/W42/P076/20261230T023831Z-official.U3xSr3/result.json) · [运行日志](../../../runs/W42/P076/20261230T023831Z-official.U3xSr3/stderr.log) |
| 上游自动化测试 | 5 项通过，54 项未选中，耗时 25.19 秒。 [pytest 记录](../../../runs/W42/P076/20261230T023831Z-upstream-test.0x70K4/stdout.log) |

| 启动异常自动化测试 | 4 项通过，耗时 5.70 秒，覆盖缺失可执行文件、启动失败日志、持久配置锁提示和执行中止。 [pytest 记录](../../../runs/W42/P076/20261230T024155Z-contract.6I7lSz/stdout.log) |

浏览器与测试进程在仅开启回环设备的独立网络命名空间运行，所有点击面向本地页面。`BH_RUNTIME_DIR` 使用短路径和 `0700` 权限，临时目录随测试清理。首次试跑中权限是 `0775`，浏览器在建立 daemon 之前按预期拒绝启动，修正后，浏览器案例和上游测试均退出 0。 [首次报错](../../../runs/W42/P076/20261230T023734Z-official.mqOIeQ/stderr.log) · [运行脚本](run-local.sh)

本轮验证了固定消息下的真实浏览器和 Agent 工具链。云模型推理、Browser Use Cloud 和全量测试未运行。
