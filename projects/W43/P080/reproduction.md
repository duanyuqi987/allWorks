# P080 Mobile MCP 环境和复现

Ubuntu 22.04 和 Node.js 24，锁文件安装后编译实际 stdio 服务。最初在独立网络和进程空间调用 README 推荐的 `mobile_list_available_devices`，当时设备列表为空。原生枚举和工具声明的上游测试 3 项通过。

工作区路径超过本机 Unix socket 的长度限制，复跑为本地 CLI 指定短临时目录，运行后证据归入当前运行目录。

```bash
bash projects/W43/P080/verify.sh official
bash projects/W43/P080/verify.sh upstream-test
bash projects/W43/P080/verify.sh contract
```

## Android 模拟器用例

Google API 34 x86_64 系统镜像与 Emulator `37.4.5-17302827` 已按官方发行摘要完整校验。本机 KVM 探针通过。Android 运行在新的进程与网络空间，由本机脚本编译并安装课程用计数器 APK。MCP 实际完成设备枚举、启动应用、读取元素边界、坐标点击和取图。两次冷启动的计数均由 0 变为 1，截图尺寸为 `720×1280`。缺少坐标且未指定元素的请求被拒绝，计数仍为 1。 [模拟器归档](../../../runs/W43/P080/20261230T063125Z-build.7Jdhq3/assets.sha256) · [系统镜像归档](../../../runs/W43/P080/20261230T063125Z-build.FLQi0Q/assets.sha256)

~~~bash
bash tools/run-check.sh W43 P080 official 370 -- \
  unshare --user --map-root-user --net --pid --fork --kill-child \
  bash "$PWD/projects/W43/P080/android-emulator-case.sh"
~~~

截图保存在该次运行的 `before.png` 和 `after.png`，摘要和实际点击坐标保存在 `metrics.json`。 [点击前](../../../runs/W43/P080/20261230T064347Z-official.qkA3h9/before.png) · [点击后](../../../runs/W43/P080/20261230T064347Z-official.qkA3h9/after.png)

## 本次验收证据

| 阶段 | 命令 | 输出 | 退出码 |
| --- | --- | --- | --- |
| 环境 | [命令](../../../runs/W43/P080/20261230T021117Z-env.w8XZeg/argv.sh) | [输出](../../../runs/W43/P080/20261230T021117Z-env.w8XZeg/stdout.log) | [退出码](../../../runs/W43/P080/20261230T021117Z-env.w8XZeg/exit-code.txt) |
| 官方案例 | [命令](../../../runs/W43/P080/20261230T064347Z-official.qkA3h9/argv.sh) | [输出](../../../runs/W43/P080/20261230T064347Z-official.qkA3h9/metrics.json) | [退出码](../../../runs/W43/P080/20261230T064347Z-official.qkA3h9/exit-code.txt) |
| 上游测试 | [命令](../../../runs/W43/P080/20261230T022736Z-upstream-test.27ngOD/argv.sh) | [输出](../../../runs/W43/P080/20261230T022736Z-upstream-test.27ngOD/stdout.log) | [退出码](../../../runs/W43/P080/20261230T022736Z-upstream-test.27ngOD/exit-code.txt) |
| 课程断言 | [命令](../../../runs/W43/P080/20261230T064538Z-contract.Kxvjss/argv.sh) | [输出](../../../runs/W43/P080/20261230T064538Z-contract.Kxvjss/metrics.json) | [退出码](../../../runs/W43/P080/20261230T064538Z-contract.Kxvjss/exit-code.txt) |
