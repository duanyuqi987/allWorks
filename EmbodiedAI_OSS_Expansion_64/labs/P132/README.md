# P132 实验复跑

在增量工程根目录执行。离线检查使用系统 Python。ROS 扩展包在项目内校验并解压。

```bash
bash scripts/run-check.sh P132 offline 30 -- unshare --user --map-root-user --net --kill-child /usr/bin/python3 -m unittest discover -v
bash scripts/run-check.sh P132 build 260 -- bash fetch-ros.sh
bash scripts/run-check.sh P132 env 55 -- bash run-isolated.sh
```

MCP 依赖计划从固定提交的 `uv.lock` 生成。第一次获取 wheel 后，可在独立环境内离线安装。

```bash
download_python=/home/ps/anaconda3/envs/lanyue-vla-dev/bin/python
"$download_python" labs/P132/lock-wheels.py cache/P132/uv.lock envs/P132/wheel-plan.json labs/P132/wheels.lock
bash scripts/run-check.sh P132 build 1300 -- env NO_PROXY=pypi.org,files.pythonhosted.org no_proxy=pypi.org,files.pythonhosted.org "$download_python" "$PWD/scripts/fetch-wheel-plan.py" "$PWD/envs/P132/wheel-plan.json"
bash scripts/run-check.sh P132 build 180 -- bash install-wheels.sh
```

[实验与证据](../../analysis/P132/EXPERIMENT.md)

通过固定源码入口和真实 MCP stdio 检查隔离图。后两条执行课程负例和上游原单测。

```bash
mcp_python="$PWD/envs/P132/venv/bin/python"
upstream="$PWD/repos/P132"
bash scripts/run-check.sh P132 env 65 -- bash run-isolated.sh "$mcp_python" -B -s "$upstream/server.py" --help
bash scripts/run-check.sh P132 official 95 -- bash run-isolated.sh "$mcp_python" -B -s check_mcp.py official
bash scripts/run-check.sh P132 contract 110 -- bash run-isolated.sh "$mcp_python" -B -s check_mcp.py contract
bash scripts/run-check.sh P132 upstream-test 95 -- bash run-isolated.sh "$mcp_python" -B -s -m pytest -q -o addopts= -p no:cacheprovider "$upstream/tests/unit"
```

用记录的命令复跑 10 项原上游集成测试。该命令改用私有 ROS 图启动 fixture，仍使用固定源码测试文件及断言。 [原集成选例命令](../../runs/W61/P132/20261230T072539Z-upstream-test.c8S4O3/argv.sh)
