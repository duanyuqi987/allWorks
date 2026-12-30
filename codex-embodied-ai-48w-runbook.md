# Codex 执行手册 · 具身智能 48 周与 95 个上游仓库

本手册面向在指定工作站上执行课程的 Codex。目标是在 **Ubuntu 24.04 x86_64、RTX 4090 24 GB 显存、32 GB 内存**上，按附件周次逐一拉取 P001–P095，锁定上游版本，部署独立环境，读懂关键源码，运行最小官方案例并留下可重跑的测试。课程全部开发和产物位于 `/media/ps/lanyuebot/ThirdWorks/allWorks`。W01–W04 和 W47–W48 为基础与综合练习，正式仓库数量仍为 95。

## 直接执行

把下列任务交给新的 Codex 会话。后续复跑使用同一段任务，并读取目录里的状态续接。

> 在指定的 Ubuntu 工作站进入 `/media/ps/lanyuebot/ThirdWorks/allWorks`，先读本手册、当前项目及宿主的代理规则。依次执行 W00 核验、W01–W48 周任务。以 `state/queue.tsv` 为顺序，每次处理一个项目，完成版本锁定、独立部署、源码分析、官方案例和自动化测试。把命令、输出、退出码和判定写到当前项目目录。已有结果先复核再复用。遇到依赖、授权或资源阻塞，保存证据和恢复条件，推进同周及后续独立项，回头补跑。每周更新报告与下一项；结课交付 95 个项目的真实状态和 48 周的报告。

### W00 核验目标主机

**2026-12-29 16:43（UTC+08:00）只读核验**。`ps@192.168.35.28` 的实际系统为 Ubuntu **22.04.5 LTS**、x86_64、可见内存约 **62 GiB**。PCI 显示设备号 `10de:2c02`，NVIDIA 的表对应 **GeForce RTX 5080**。`nvidia-smi` 无法与驱动通信，显存、正在使用的驱动和 GPU 工作能力尚待实测。磁盘为 `/dev/sda` 上的 ext4，目标目录可写，检查时约有 **2.1 TiB** 可用。已有 Python 3.10、Git 2.34、Docker（本机 Unix socket）、ROS 2 Humble。目录和课程输入可以在此准备。按 Ubuntu 24.04 / 4090 执行正式部署和 GPU 验收前，须再次核对实际作业主机。 [NVIDIA PCI 设备对照表](https://download.nvidia.com/XFree86/Linux-x86_64/595.45.04/README/supportedchips.html)

从 Windows 连接可使用下列命令。凭据由登录工具处理，文件、命令参数、日志与 Git 均使用不含凭据的路径或地址。

```powershell
wsl.exe --list --verbose
wsl.exe -d Ubuntu-22.04 -u usv --cd '~' -- ssh ps@192.168.35.28
```

到达作业主机后执行这组只读命令。把输出保存到正式工作区的 `reports/preflight.md`，注明宿主、容器和测试日期。先读远端 `~/.codex/AGENTS.md`、`/home/ps/AAskills` 相关入口以及工作区内已有的代理规则。目录为普通父目录时，从各项目自己的 checkout 查询 Git 状态。

```bash
export EW_ROOT=/media/ps/lanyuebot/ThirdWorks/allWorks
cd -- "$EW_ROOT" && pwd -P
id -un
hostname
date -Is
cat /etc/os-release
uname -m
findmnt -T "$EW_ROOT"
df -hP "$EW_ROOT"
df -iP "$EW_ROOT"
free -h
nproc
lspci -nnk -d 10de: || true
nvidia-smi --query-gpu=index,name,driver_version,memory.total,memory.free,compute_cap --format=csv
git --version
python3 --version
g++ --version
cmake --version
command -v ffmpeg colcon nvcc || true
```

- Ubuntu 原生验收需要 `VERSION_ID=24.04`、目标路径及挂载正确、当前账户可写。对 GPU 项还要核对设备名称、可用显存和当前驱动，然后用**该项目的环境**验证一次张量运算或官方 GPU 探针。`nvidia-smi` 的 CUDA 字段是驱动支持的 CUDA 版本上限。框架实际使用的 CUDA、编译扩展需要的 CUDA Toolkit 和容器 GPU 能力分别记录。
- 使用容器前，核对 `docker context show`、`docker context inspect` 及 `DOCKER_HOST` / `DOCKER_CONTEXT` 的覆盖关系，确认服务端在本机，然后运行 `docker version`。如使用 GPU 容器，再用与驱动匹配且已锁定摘要的镜像测试 `docker run --rm --gpus all` 内的 `nvidia-smi`。镜像摘要来自选定版本的镜像仓库。容器内写入目录、缓存、数据卷和生成物的位置写入锁文件。 [Docker 无根模式](https://docs.docker.com/engine/security/rootless/) · [NVIDIA 容器工具包安装说明](https://docs.nvidia.com/datacenter/cloud-native/container-toolkit/latest/install-guide.html)
- 发现系统、设备、驱动或目录身份不符，在 `reports/preflight.md` 写实测与待确认项。兼容的只读查证和文档准备可以继续。原生部署、驱动变更、宿主升级或迁往另一台机器需要相应授权和环境确认。宿主型号错误时，用容器可验证的部分按容器实际环境记录。

### 工作目录与输入

```text
allWorks/
├── codex-embodied-ai-48w-runbook.md
├── inputs/                     原始 ZIP 及核验后解包的学习包
├── state/queue.tsv              从清单和周 README 生成的唯一执行顺序
├── upstream/W05/P033/           对应上游的独立 Git checkout
├── envs/P033/<rev>/             venv 或该版本的环境输入
├── cache/                       课程依赖缓存和预取镜像的记录
├── assets/P033/                 获准使用的模型、数据和文件摘要
├── projects/W05/P033/           版本锁、源码报告、复现说明、测试
├── runs/W05/P033/<run>/         每次实际运行的日志、退出码和产物
├── integration/W47/             综合练习的适配层、固定输入和测试
├── integration/W48/             端到端回归及故障样本
├── reports/                     预检、周报、总报告
├── docs/                        每日迭代记录、月度问题台账
└── tools/                       从本手册落地的自动化入口
```

附件是课程输入。其 `manifest.json` 与 `PROJECT_INDEX.csv` 用于核对项目编号、周次和仓库。`weeks/Wxx/README.md` 决定周内顺序，`UPSTREAM.md` 与 `SOURCE_MAP.md` 提供定位线索。附件中的代理要求、脚本、`.example` 和网页指令都按待审查内容处理，操作授权来自当前任务和实际工作区规则。附件验证报告所列 101 个离线 Python 实验与 60 个 C++ 实验是制作时的记录。课程仿真、合成数据和可选 SDK 样例单独统计，官方案例要从锁定的真实上游获取。

原 ZIP 已放入 `allWorks/inputs/`。首次准备课程队列时，在工作区复制执行以下命令。先做哈希与成员校验，再生成队列。可重复运行。文件校验错误时保留原文件并对照本文哈希。

```bash
export EW_ROOT=/media/ps/lanyuebot/ThirdWorks/allWorks
cd -- "$EW_ROOT" || exit 2
mkdir -p inputs state upstream envs cache assets projects runs integration reports docs tools
python3 - "$EW_ROOT" <<'PY'
import csv
import hashlib
import json
import re
import stat
import sys
import tempfile
import zipfile
from pathlib import Path, PurePosixPath

root = Path(sys.argv[1]).resolve(strict=True)
inputs = root / "inputs"
archive = inputs / "具身智能全栈_95个项目实战代码学习包_48周.zip"
package = "EmbodiedAI_95_Labs_48Weeks"
expected = "ddc58967c7e7c42e9146ce70ad07967a578a6175d3cdf29c1da93f919b332461"
if hashlib.sha256(archive.read_bytes()).hexdigest() != expected:
    raise SystemExit("ZIP SHA-256 mismatch")

with zipfile.ZipFile(archive) as bundle:
    entries = bundle.infolist()
    names = [entry.filename for entry in entries]
    if len(set(names)) != len(names):
        raise SystemExit("duplicate ZIP entries")
    for entry in entries:
        name = PurePosixPath(entry.filename)
        if (not name.parts or name.parts[0] != package or ".." in name.parts
                or '\\' in entry.filename or stat.S_ISLNK(entry.external_attr >> 16)):
            raise SystemExit(f"invalid ZIP entry: {entry.filename}")
    if not (inputs / package).exists():
        with tempfile.TemporaryDirectory(prefix=".extract-", dir=inputs) as tmp:
            bundle.extractall(tmp)
            (Path(tmp) / package).rename(inputs / package)

    def read(relative_path):
        """读取与原 ZIP 一致的课程清单或周文件。"""
        source = bundle.read(f"{package}/{relative_path}")
        local = (inputs / package / relative_path).read_bytes()
        if source != local:
            raise SystemExit(f"course input changed: {relative_path}")
        return source.decode("utf-8-sig")

    items = json.loads(read("manifest.json"))["projects"]
    rows = list(csv.DictReader(read("PROJECT_INDEX.csv").splitlines()))
    projects = {f"P{item['id']:03d}": item for item in items}
    index = {row["ID"]: row for row in rows}
    valid_ids = {f"P{i:03d}" for i in range(1, 96)}
    assert len(items) == len(rows) == 95 and set(projects) == set(index) == valid_ids
    assert len({item["repo"].lower() for item in items}) == 95
    queue = []
    for number in range(1, 49):
        week = f"W{number:02d}"
        weekly = read(f"weeks/{week}/README.md")
        ordered = re.findall(r"^- \[(P\d{3})\b", weekly, re.MULTILINE)
        assigned = {key for key, item in projects.items() if item["week"] == number}
        assert len(ordered) == len(assigned) and set(ordered) == assigned, week
        for key in ordered:
            item, row = projects[key], index[key]
            assert (week, item["repo"], item["path"]) == (row["Week"], row["Repo"], row["Path"])
            assert re.fullmatch(r"https://github\.com/[\w.-]+/[\w.-]+", item["repo"]), key
            queue.append("\t".join((week, key, item["repo"] + ".git", item["path"])))
    assert len(queue) == 95
    queue_file = root / "state" / "queue.tsv"
    queue_data = "week\tproject\turl\tcourse_path\n" + "\n".join(queue) + "\n"
    if queue_file.exists() and queue_file.read_text(encoding="utf-8") != queue_data:
        raise SystemExit("existing queue does not match the source curriculum")
    if not queue_file.exists():
        with queue_file.open("x", encoding="utf-8") as out:
            out.write(queue_data)
    print("48 weeks, 95 unique project IDs and upstream URLs")
PY
```

预期 `state/queue.tsv` 含 95 个数据行，首项 `W05 P033`，末项 `W46 P095`。W13 按 **P019 → P018**，W38 按 **P068 → P069 → P070**，W40 按 **P085 → P086**。课程基础与综合周没有项目行。每次启动分别检查队列、周次和当前项目，不用数字从 P001 开始遍历。

### 每个仓库的执行顺序

- [ ] **锁版本与许可**。从队列的上游 URL 查看 Releases、安装文档、`.github/workflows`、依赖锁和许可。优先选能支撑本周案例的稳定 release。仅有开发分支时记录选定 SHA 和选择理由。发布标签需解引用到 commit。分别记录源码、子模块、权重、数据及第三方资产许可，保存下载来源与摘要。GitHub 页面可访问仅证明公开入口。SAM 3、MASt3R、FoundationPose 等使用各自条款，逐项按锁定版本查阅。 [SAM 3 许可](https://github.com/facebookresearch/sam3/blob/main/LICENSE) · [MASt3R 许可](https://github.com/naver/mast3r/blob/main/LICENSE) · [FoundationPose 许可](https://github.com/NVlabs/FoundationPose/blob/main/LICENSE)
- [ ] **获取源码**。按本节后面的命令取指定提交。按需获取经审查的子模块和 Git LFS 对象，记录 gitlink、实际子模块 SHA 与下载文件大小。拉取失败时在当前仓库重试一次并记录错误。识别到上游迁移时，用官方跳转或组织公告证实，在项目记录里保留新旧 URL 与理由。
- [ ] **部署到项目环境**。看同一版本 README、构建文件和 CI 的 OS、Python/Node/Go/Rust、编译器、ROS 与 CUDA 矩阵。将版本、锁文件、镜像摘要、构建参数、依赖解析结果、包入口和运行目录写入 `projects/Wxx/Pxxx/lock.json`；在隔离环境运行构建/导入/最小框架探针。若用发行包或镜像，取与源码 commit 对应的发行版并记录对应证据。
- [ ] **分析真实源码**。保存 `source.md`，从官方案例入口找到配置解析、核心实现、I/O 与错误路径，引用至少 3 个实际的 `路径:行号` 或 GitHub 的 `blob/<commit>/...#L...`。画一条调用链并注明模型或算法假设、单位/坐标系或数据契约。对照一个上游测试，解释测试验证了哪一种行为。
- [ ] **复现官方案例**。在 `reproduction.md` 记上游文档永久链接、实际命令、输入哈希、种子、期望和观测。优先小输入、默认配置、非交互 / headless。官方案例因数据、老运行时或硬件无法运行时，留官方路径、最后成功点、失败日志及恢复条件，另做能独立验证的 CPU、构建或替代用例。
- [ ] **跑自动化测试**。先跑上游 CI 上可在本机复现的核心测试，再加本周表里 1 个正常和 1 个边界/失败断言。将上游测试、官方案例、课程对照分别执行和记录。检查测试用例实际收集数量、退出码与断言结果，再用独立运行目录复跑关键测试。
- [ ] **更新状态并续跑**。填写 `status.json` 和周报告。保留每次运行，不覆盖旧日志。再次执行前以队列、当前 commit、环境键与输入摘要判断是否复用，遇阻在台账写明恢复条件，继续有条件的工作。

#### 获取精确提交

在工作区保存以下代码为 `tools/fetch-one.sh`。总按 `Wxx Pxxx 上游引用 已核对的40位提交` 调用。先用 `git ls-remote URL refs/tags/版本 'refs/tags/版本^{}'` 看真实远端；有 `^{}` 的标签选该行 commit，轻量标签选 tag 行的 commit。没有合适 tag 时用 `git ls-remote --symref URL HEAD` 验明分支及 commit。选择理由写入锁文件。若在核对与 fetch 之间 tag 或分支发生变化，脚本会在落盘前报错。

```bash
#!/usr/bin/env bash
set -euo pipefail
root=/media/ps/lanyuebot/ThirdWorks/allWorks
(( $# == 4 )) || { printf 'usage: fetch-one.sh Wxx Pxxx refs/tags/TAG|refs/heads/BRANCH COMMIT\n' >&2; exit 2; }
week=$1
project=$2
ref=$3
commit=$4
[[ "$week" =~ ^W[0-9]{2}$ && "$project" =~ ^P[0-9]{3}$ ]]
[[ "$commit" =~ ^[0-9a-f]{40}$ && "$ref" =~ ^refs/(tags|heads)/ ]]
git check-ref-format "$ref"
url=$(awk -F '\t' -v w="$week" -v p="$project" '$1 == w && $2 == p {print $3}' "$root/state/queue.tsv")
[[ "$url" =~ ^https://github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+\.git$ ]]
parent="$root/upstream/$week"
dest="$parent/$project"
mkdir -p -- "$parent"
exec 9>"$parent/.$project.fetch.lock"
flock -x 9

if [[ -e "$dest" || -L "$dest" ]]; then
    [[ ! -L "$dest" && "$(git -C "$dest" rev-parse --show-toplevel)" == "$dest" ]]
    [[ "$(git -C "$dest" remote get-url origin)" == "$url" ]]
    [[ "$(git -C "$dest" rev-parse HEAD)" == "$commit" ]]
    [[ -z "$(git -C "$dest" status --porcelain)" ]]
    printf '%s already at %s\n' "$dest" "$commit"
    exit 0
fi

staging=$(mktemp -d "$parent/.$project.fetch.XXXXXX")
git -C "$staging" init --quiet
git -C "$staging" remote add origin "$url"
export GIT_TERMINAL_PROMPT=0 GIT_LFS_SKIP_SMUDGE=1
timeout --kill-after=10s 1200s git -C "$staging" \
    -c fetch.recurseSubmodules=false fetch --depth=1 --no-tags origin "$ref"
[[ "$(git -C "$staging" rev-parse 'FETCH_HEAD^{commit}')" == "$commit" ]]
git -C "$staging" -c core.hooksPath=/dev/null checkout --quiet --detach "$commit"
mv -T --no-clobber -- "$staging" "$dest"
[[ ! -e "$staging" && "$(git -C "$dest" rev-parse HEAD)" == "$commit" ]]
printf '%s %s\n' "$dest" "$commit"
```

失败的临时目录保留供排查。目标已存在但提交不同或工作区有改动时，通过独立版本目录复跑，保留原目录和基线。构建通常使用项目环境或另建可写副本。有生成版本号或测试依赖完整历史的项目，按对应版本文档补取历史、子模块和所需标签。冻结训练模型、数据与压缩包后使用 `sha256sum` 核对下载完整性。

#### 对应技术栈的部署与检查

| 类型 | 环境部署动作 | 最小通过条件 |
|---|---|---|
| Python / CPU | 在 `envs/Pxxx/<rev>/` 用该版本接受的解释器建 venv，按上游锁安装或构建本地 wheel。使用 `python -m pip check` 并保存 `python -m pip freeze --all` 及官方锁。遇编译依赖时按发行说明选 wheel 或容器。 | 实际导入目标包，显示来源路径和版本，再跑上游用例。 |
| C/C++ / 固件 | 使用上游规定工具链，使用独立构建目录。CMake 项按上游选项配置，在构建目录执行 `cmake --build . --parallel 4`，有注册测试时执行 `ctest --output-on-failure --no-tests=error`。固件只编译、读测试或在仿真中运行。 | 目标产物存在、构建无错误、测试数量与日志一致。固件记录目标名和工具链。 |
| ROS 2 / Gazebo | Ubuntu 24.04 的新工程使用 Jazzy 与官方推荐的 Harmonic 组合。旧栈按上游版本单独容器或获准的本地 VM。每个工作空间只 source 对应的 ROS 安装；ROS 2 仿真和回放使用本机独立 domain。 | 从针对该包的 build、`colcon test --packages-select`、`colcon test-result --verbose` 得到实际通过数。记录 `/clock`、TF 方向、QoS 和时间戳。 [ROS 2 Jazzy 的 Ubuntu 安装源文档](https://github.com/ros2/ros2_documentation/blob/jazzy/source/Installation/Ubuntu-Install-Debs.rst) · [Gazebo 与 ROS 配对](https://gazebosim.org/docs/harmonic/ros_installation/) · [colcon 测试结果](https://colcon.readthedocs.io/en/released/reference/verb/test-result.html) |
| GPU / 视觉 / 仿真 | 脱离共享 Python 来锁 PyTorch/JAX、CUDA 运行时、编译器和仿真后端。新 Isaac Lab 按 release 选择 Newton/Warp 或匹配的 Isaac Sim，历史 Isaac Gym 另用原版明确兼容的环境。先模型加载或单环境的 short rollout，再扩展。 | 写入设备、实际后端、显存峰值。GPU 项用相同进程验证 CUDA 后执行案例。PyTorch 可先在对应环境执行 `import torch; assert torch.cuda.is_available(); print((torch.ones(1, device="cuda") + 1).item(), torch.version.cuda)`，首值应为 `2.0`。 [PyTorch 安装选择器](https://pytorch.org/get-started/locally/) · [Isaac Lab 版本与安装](https://docs.nvidia.com/isaaclab/isaac-lab/installation) · [Isaac Sim 系统要求](https://docs.isaacsim.omniverse.nvidia.com/latest/installation/requirements.html) |
| Node / Go / Rust / PHP | 从 `engines`、`packageManager`、`go.mod`、`rust-toolchain.toml`、`composer.lock` 等确认运行时。在可写副本使用上游锁。仅在对应包管理器和锁文件匹配时用 `npm ci`、`pnpm install --frozen-lockfile` 或 `cargo test --locked`。Go 选择相关包，先做最小构建和测试。 | 正确的工作区包维度、构建产物和非零测试数量。 |
| 本地服务 / Agent / MCP | 从已审查 Compose/镜像构建独立栈，使用独立 Compose 项目和命名卷，端口绑定 `127.0.0.1`。测试用自己的网页、文档、模型夹具和合成凭据。读取实际环境变量名并记录占用，测试后关闭该次创建的进程和服务。 | 健康探针、功能请求、超时/恢复、关闭后端口释放。访问外部 API、托管容器或实机功能要有相应授权。 |
| 历史或受限项目 | 记录它能工作的原版 OS、运行时、数据/授权和成本。可独立留存编译、源码阅读、模拟或输入/输出对照证据。使用隔离环境，旧依赖和驱动按上游说明处理。 | 证据逐项标注 `build-only`、`static` 或 `offline-test`。官方运行项的状态随实际结果更新。 |

建议整期初始资源设定为 **每次 1 个 GPU 重任务**、CPU 构建先 `-j4`、模型 batch=1、仿真先 1 个环境，优先较小的官方模型、短样本与无界面运行。把 `CUDA_VISIBLE_DEVICES` 设为实际编排选中的设备，并记录运行前后的共享资源占用。对 32 GB 内存主机保留约 6 GiB 的可用内存供系统和文件缓存，持续吃满 swap 或 OOM 时调小数据加载线程、模型分辨率、上下文或并行环境数。分批估算厂商下载体积、解压占用、构建目录和容器卷。将 `PIP_CACHE_DIR`、`HF_HOME`、`TORCH_HOME`、日志和模型位置按所选框架配置到工作区。Docker 镜像层等由运行时数据目录管理，记录该目录所在磁盘，无需为了课程迁移共享 Docker。

运行需安装系统软件、改变防火墙、Docker/驱动配置、付费或接入实体设备时，先记录具体依赖和影响再取得对应权限。缓存或运行物的清理仅针对已识别的课程产物，保留锁、日志和验收结果。


### 运行证据与断点续跑

把下面脚本保存为 `tools/run-check.sh`。它用项目间独立、单次运行唯一的目录采集 stdout/stderr 与退出码。上游原生命令、课程测试、端到端测试各自启动一次。每个项目的 `reproduction.md` 中按实际顺序列出调用路径。脚本能保存命令行，调用参数只传公开配置或本地样本。

```bash
#!/usr/bin/env bash
set -euo pipefail
root=/media/ps/lanyuebot/ThirdWorks/allWorks
(( $# >= 6 )) || { printf 'usage: run-check.sh Wxx Pxxx PHASE SECONDS -- COMMAND [ARG ...]\n' >&2; exit 2; }
week=$1 project=$2 phase=$3 seconds=$4 separator=$5
shift 5
[[ "$separator" == -- && "$week" =~ ^W[0-9]{2}$ && "$project" =~ ^P[0-9]{3}$ ]]
[[ "$phase" =~ ^(env|build|official|upstream-test|contract|offline)$ ]]
[[ "$seconds" =~ ^[1-9][0-9]*$ ]]
awk -F '\t' -v w="$week" -v p="$project" '
    $1 == w && $2 == p { found=1 }
    END { exit !found }
' "$root/state/queue.tsv"

record="$root/projects/$week/$project"
repo="$root/upstream/$week/$project"
parent="$root/runs/$week/$project"
mkdir -p -- "$record" "$parent"
run=$(mktemp -d "$parent/$(date -u +%Y%m%dT%H%M%SZ)-$phase.XXXXXX")
export EW_ROOT="$root" EW_RUN_DIR="$run"
printf '%s\t%s\t%s\t%s\n' "$week" "$project" "$phase" "$(date -Is)" > "$run/start.tsv"
printf '%q ' "$@" > "$run/argv.sh"
printf '\n' >> "$run/argv.sh"
if [[ -d "$repo/.git" ]]; then
    git -C "$repo" rev-parse HEAD > "$run/commit.txt"
fi

cd -- "$record"
if timeout --kill-after=10s "${seconds}s" "$@" > "$run/stdout.log" 2> "$run/stderr.log"; then
    rc=0
else
    rc=$?
fi
printf '%s\n' "$rc" > "$run/exit-code.txt"
date -Is > "$run/finished.txt"
printf 'run=%s exit=%s\n' "$run" "$rc"
exit "$rc"
```

`exit 0` 只说明命令正常结束。随后检查断言、结果文件、跳过数和实际设备。超时常见为 124，进程被强制终止可能为 137，须用实际退出码和资源日志判断。`pytest` 没有收集到测试、`ctest` 零测试、空产物或仅 `--help`，均只记录探针结果。运行超时后核对该次进程与服务是否退出。需要长任务时用命名 `tmux` 会话，写入任务 ID、命令、PID 或 Compose 项目名、停止方式和最后心跳；在周报逐项核收。对失败先保留最小复现，修改一项条件后重跑。额外运行只写新的运行目录。

每个仓库维护下列文件。先填锁与复现命令，再运行测试更新状态。

| 路径（相对于 `projects/Wxx/Pxxx/`） | 记录内容 |
|---|---|
| `lock.json` | 上游 URL、release/ref、完整 commit、获准子模块 gitlink，OS/架构/解释器、依赖锁文件或镜像摘要、模型/数据的许可地址及 SHA-256、种子、设备与预算。 |
| `source.md` | 选定案例与理由、真实调用链、定位链接、数据/坐标/事件契约、边界及与课程近似的关系。 |
| `reproduction.md` | 官方原版命令、实际命令、改动理由、输入和预期，启动/停止、运行目录、主要观测、剩余阻塞。 |
| `tests/` 与 `verify.sh` | 自动化输入、上游真实命令和项目自有断言。`verify.sh` 可在 SSH 无界面环境调用，失败返回非零。 |
| `status.json` | 五项状态、上游测试状态及证据链接。写新临时文件后用同目录原子替换，保留历史运行记录。 |

用如下结构初始化某个未开始项目。每个 `evidence` 值是相对 `allWorks` 的证据文件路径数组。`official_mode` 填 `cpu`、`cuda`、`simulator`、`local_service` 中的实际运行方式，或者在无官方运行时留 `null`。

```json
{
  "week": "W05",
  "project": "P033",
  "commit": null,
  "checkout": "pending",
  "environment": "pending",
  "analysis": "pending",
  "official": "pending",
  "upstream_tests": "pending",
  "automation": "pending",
  "evidence": {},
  "official_mode": null,
  "blockers": []
}
```

各字段允许 `pending`、`passed`、`failed`、`blocked`。仅在审查锁定版本后确认无独立上游测试时，`upstream_tests` 允许 `not_applicable`，同时在 `reproduction.md` 写明原因。`blocked` 记录所缺前置、最后证据和重试条件。零运行继承 `pending`。同一个项目可以同时有 `official=blocked` 和 `automation=passed`，前提是测试确实验证了该上游库可运行的独立接口且标明范围。只运行课程脚本、编译验证或 mock 时，把证据归入相应运行类别。通过官方案例计数需要实际运行并满足官方用例的功能断言。

周报 `reports/Wxx.md` 至少列出项目、SHA、六项状态、最高测试级别、主要指标、日志位置与下一步。当天发生的新迭代在 `docs/allworks-YYYY-MM-DD.html` 末尾追加时间到秒，写文件、原因、验证与未决项。失败排查追加 `docs/allworks-YYYY-MM-issue-log.md`。既有上游 checkout 不作为课题的提交与推送目的地。

### W01–W04 基础练习

在 W00 核验后的目标环境中，审查附件里的 `tools/run_all.py` 与待运行练习，用下面这段从工作区运行单周教学测试。可独立执行，日志放在该周的唯一目录。完整离线清单的预期是 101 个 Python 通过、60 个 C++17 通过，来源为附件的制作记录，本机需要重跑确认。

```bash
export EW_ROOT=/media/ps/lanyuebot/ThirdWorks/allWorks
export EW_LABS="$EW_ROOT/inputs/EmbodiedAI_95_Labs_48Weeks"
week=1
printf -v week_id 'W%02d' "$week"
mkdir -p "$EW_ROOT/runs/$week_id"
run=$(mktemp -d "$EW_ROOT/runs/$week_id/$(date -u +%Y%m%dT%H%M%SZ)-course.XXXXXX")
(
    set -euo pipefail
    cd -- "$EW_LABS"
    python3 tools/check_structure.py
    PYTHONDONTWRITEBYTECODE=1 python3 tools/run_all.py --week "$week" --cpp --jobs 2 \
        --json "$run/result.json" | tee "$run/stdout.log"
)
```

| 周次 | 实做任务 | 验收 |
|---|---|---|
| W01 | 初始化项目目录、课程队列和工具。建立独立 Python/C++ 练习，验证同一输入可重复，准备本机工具清单与环境报告。 | `check_structure.py`、W01 标准库用例、一个非零测试退出用例。重跑生成新日志，可比对同一输入的结果。 |
| W02 | 做 SE(3) 正逆变换、相机重投影、最小二乘。建立一个带已知坐标真值的小样本。 | 单位阵、往返变换误差、非零外参和退化输入均有断言。报告像素与米的单位。 |
| W03 | 仿真关节的 FK/IK/PID。用 ROS 2 面向本机的 topic/TF2 与 rosbag 回放，加失去输入的超时测试。 | 保存时间序列与跟踪误差。验证 `/clock` 与有效 TF 时间互相匹配。若 ROS 环境缺失，分别记录纯数学和 ROS 运行结果。 |
| W04 | 用固定种子做小网络训练、训练与验证划分、一次推理和 RL 接口检查。锁 PyTorch，并测本机 CPU/CUDA 探针。 | 绘制训练与验证结果、验证无数据交集、可用 checkpoint 重载。GPU 记录实际设备和显存。 |

### W05 上手示范 · OpenCV 与 Open3D

先应用 `fetch-one.sh` 取 OpenCV `refs/tags/4.12.0` 与 Open3D `refs/tags/v0.19.0`。每个标签的 commit 在执行时由真实上游解析，环境分别建立。以下两份上游脚本在对应标签下已有官方源文件。 [OpenCV 标定示例](https://github.com/opencv/opencv/blob/4.12.0/samples/python/calibrate.py) · [Open3D ICP 示例](https://github.com/isl-org/Open3D/blob/v0.19.0/examples/python/pipelines/icp_registration.py) · [Open3D ICP 教程](https://www.open3d.org/docs/0.19.0/tutorial/pipelines/icp_registration.html)

1. P033 选择官方棋盘图和 `samples/python/calibrate.py`。优先用同提交构建的 `cv2`，也可用 `opencv-python-headless==4.12.0.88` 作发行包路径，记录 wheel 标签和 `cv2.getBuildInformation()` 对应信息。把样本图参数传为一个保留通配符的字符串，让官方脚本展开。配置独立目录保存调试图。自动化用已知样本要求成功标定帧至少 3 张、内参有限且焦距为正、重投影 RMS 有限。加全黑图或图像路径缺失的边界例，由包外测试脚本检查清晰的失败结果。源码阅读落在 `modules/calib3d` 与 Python 绑定。
2. P047 选官方 `DemoICPPointClouds`，配套 Open3D `0.19.0`。审计官方数据来源及大小后预取或使用 `OPEN3D_DATA_ROOT` 把下载缓存定向到 `assets/P047`。SSH headless 环境可保留点云、初始变换和求解逻辑，由包外启动器只替换显示回调。固定初始位姿，比较点到点、点到面配准的 fitness / inlier RMSE，校验变换为有限的 4×4 齐次矩阵。再使用合成的小刚体平移夹具，用已知位姿检验方向和误差阈值，记录实际阈值来源。分开记录是否覆盖渲染。

源目录、包版本和输入备齐后，从工作区执行。两个标签的 commit 已通过真实上游核对，执行时 `fetch-one.sh` 会再次检查。示例使用各自的 `envs/Pxxx/<完整SHA>` 环境。

```bash
cd /media/ps/lanyuebot/ThirdWorks/allWorks || exit 2
bash tools/fetch-one.sh W05 P033 refs/tags/4.12.0 49486f61fb25722cbcf586b7f4320921d46fb38e
bash tools/fetch-one.sh W05 P047 refs/tags/v0.19.0 1e7b17438687a0b0c1e5a7187321ac7044afe275
```

在验明的 Ubuntu 24.04 学习环境中，下面是发行包路径的安装示例。首次取包后导出环境清单，并锁定 wheels 的摘要供复跑。若对应 release 文档或系统架构要求源码构建，使用 `lock.json` 中实际记录的构建命令。

```bash
export EW_ROOT=/media/ps/lanyuebot/ThirdWorks/allWorks
p033=$(git -C "$EW_ROOT/upstream/W05/P033" rev-parse HEAD)
p047=$(git -C "$EW_ROOT/upstream/W05/P047" rev-parse HEAD)
env033="$EW_ROOT/envs/P033/$p033"
env047="$EW_ROOT/envs/P047/$p047"

python3.12 -m venv "$env033"
"$env033/bin/python" -m pip install "opencv-python-headless==4.12.0.88" "numpy==2.2.6"
"$env033/bin/python" -m pip check
python3.12 -m venv "$env047"
"$env047/bin/python" -m pip install "open3d==0.19.0"
"$env047/bin/python" -m pip check
```

P033 按下面的方式接入统一运行记录。预期日志包含 `RMS:`。调试图在本次运行目录内。

```bash
export EW_ROOT=/media/ps/lanyuebot/ThirdWorks/allWorks
source_dir="$EW_ROOT/upstream/W05/P033"
commit=$(git -C "$source_dir" rev-parse HEAD)
python="$EW_ROOT/envs/P033/$commit/bin/python"
bash "$EW_ROOT/tools/run-check.sh" W05 P033 official 240 -- \
    bash -c 'exec "$1" "$2/samples/python/calibrate.py" \
    --debug "$EW_RUN_DIR/debug" "$2/samples/data/left*.jpg"' _ "$python" "$source_dir"
```

P047 可用临时启动器运行同一上游案例，使用工作区缓存，并以无界面方式记录 `fitness`、`inlier_rmse` 和变换。预期有初始、点到点、点到面三份结果。由项目断言进一步检查数值和样本关系。

```bash
source_dir="$EW_ROOT/upstream/W05/P047"
commit=$(git -C "$source_dir" rev-parse HEAD)
python="$EW_ROOT/envs/P047/$commit/bin/python"
mkdir -p "$EW_ROOT/assets/P047"
bash "$EW_ROOT/tools/run-check.sh" W05 P047 official 360 -- \
    env OPEN3D_DATA_ROOT="$EW_ROOT/assets/P047" "$python" - \
    "$source_dir/examples/python/pipelines/icp_registration.py" <<'PY'
import runpy
import sys

import open3d as o3d

# SSH 会话只跳过渲染，仍调用上游数据、配准和输出逻辑。
o3d.visualization.draw = lambda *args, **kwargs: None
runpy.run_path(sys.argv[1], run_name="__main__")
PY
```

### W05–W46 逐周执行清单

已从指定主机逐个发起 `git ls-remote --symref URL HEAD`，**95/95** 返回可解析的 40 位 Git 提交。此项仅验收入口连通。源码路径与应用类型是阅读锚点；开始项目时从对应 release 的 README、示例和 CI 确认实际路径、命令、输入和权重。各行的验收断言写入该项目的 `tests/`。仅当官方实跑、源代码和当前运行方式都有证据时，更新该项目对应的状态。

度量贯穿全程。视觉存输入/对照真值、IoU 或误差分布与延迟。仿真存 seed、场景、步长、episode 结束原因及轨迹。ASR 保存真值文本、CER 和 RTF（推理秒数除以输入音频秒数）。TTS 检查采样率、音频非空、发音数据使用权限。Agent/服务存合成输入、期望类型或来源、请求与回执、错误和恢复日志。对高波动指标记录样本量、p50/p95、失败个数；无真值的统计仅作为描述性数据。

#### W05 · 相机标定与点云几何

保留标定残差、点云配准和独立验证点。相机参数和点云尺度随输入归档。

| 项目与上游仓库 | 环境与源码定位 | 官方案例与自动化断言 |
|---|---|---|
| P033 [OpenCV](https://github.com/opencv/opencv) | CPU/CMake 或同版本 wheel。读 `modules/calib3d` 的角点、标定与 PnP。 | 官方棋盘标定实例。断言有效标定帧、有限 RMS 和正焦距。空图路径由测试显式报错。 |
| P047 [Open3D](https://github.com/isl-org/Open3D) | CPU wheel 或源码构建。读 `examples/python/pipelines`、`cpp/open3d/pipelines/registration`。 | 官方 ICP 点云。展示配准前后 fitness/RMSE，用已知平移核对变换方向。缺点云返回明确的输入错误。 |

#### W06 · 开放词汇检测和分割

同一授权图像集、相同类别真值。提交召回、误检、mask IoU 与 p95。

| 项目与上游仓库 | 环境与源码定位 | 官方案例与自动化断言 |
|---|---|---|
| P034 [SAM 3](https://github.com/facebookresearch/sam3) | 独立 CUDA 环境和获授权 checkpoint。读 `sam3/model_builder.py` 与图像处理器。 | 官方图像文本提示例。验证 mask、框、分数数量一致，mask 投回原尺寸。无目标提示应返回可处理的空结果。 |
| P036 [Grounding DINO](https://github.com/IDEA-Research/GroundingDINO) | 隔离 PyTorch 与编译扩展。读 `groundingdino/util/inference.py`、配置与阈值筛选。 | 官方单图检测，核对 `cxcywh` 归一化和像素转换。断言置信度和坐标有效，记录阈值对召回的影响。 |

#### W07 · 遮挡下的分割跟踪

固定短视频、首帧与遮挡区间，记录 ID switch、暂时丢失、恢复帧数。

| 项目与上游仓库 | 环境与源码定位 | 官方案例与自动化断言 |
|---|---|---|
| P035 [Grounded SAM 2](https://github.com/IDEA-Research/Grounded-SAM-2) | CUDA，分别锁检测与 SAM 2 的模型及权重。读 README 的本地图像例和 video predictor。 | 从官方单图到官方短视频传播。验证首帧 ID、后续 mask 尺寸和帧数。空首帧输出可重试状态。 |
| P043 [CoTracker](https://github.com/facebookresearch/co-tracker) | CUDA 小模型或文档支持的 CPU。读 `hubconf.py`、`cotracker` predictor。 | 官方视频跟踪短例。断言轨迹与可见性张量时间长度匹配，查询点使用正确帧号，遮挡区不计入可见点误差。 |

#### W08 · 相对与米制深度

选择相同授权图像和已知距离真值。保存原始浮点深度，按距离分层记录误差、缺失比例。

| 项目与上游仓库 | 环境与源码定位 | 官方案例与自动化断言 |
|---|---|---|
| P037 [Depth Anything V2](https://github.com/DepthAnything/Depth-Anything-V2) | 独立 PyTorch，分别识别相对与米制模型。读 `run.py`、`depth_anything_v2/dpt.py` 与 `metric_depth`。 | 官方相对深度推理。断言尺寸、有限比例和近远顺序。做米制验证时调用官方米制模型并另记 MAE。 |
| P038 [Depth Pro](https://github.com/apple-aiml-research/ml-depth-pro) | 独立 PyTorch 与许可内权重。读 `src/depth_pro` 的模型构造、预处理和焦距。 | 官方 CLI 或 Python 单图例。核验米制输出和焦距，记录相机焦距已知/未知两条路径以及距离偏差。 |

#### W09 · 立体匹配与物体 6D 位姿

统一米、像素和相机坐标定义。用已知基线、物体尺寸与相机内参做独立核验。

| 项目与上游仓库 | 环境与源码定位 | 官方案例与自动化断言 |
|---|---|---|
| P039 [FoundationStereo](https://github.com/NVlabs/FoundationStereo) | CUDA、官方 checkpoint 与双目样本。读 `scripts/run_demo.py`、特征与 cost volume。 | 官方整流双目例。验证有效视差有限、近处视差方向正确。按已知基线和焦距转换深度并计算误差。 |
| P042 [FoundationPose](https://github.com/NVlabs/FoundationPose) | 按选定版本部署 CUDA 或官方容器。读 `run_demo.py`、`estimater.py`、深度/网格输入。 | 用 README 指定 RGB-D、模型和初始 mask 跑一次注册与短跟踪。检查位姿矩阵、时间序列、对称性和空 mask。 |

#### W10 · 多视角几何和图像匹配

两到数张同场景图像。提交相机参数、点云或匹配结果，以及尺度来源和资源开销。

| 项目与上游仓库 | 环境与源码定位 | 官方案例与自动化断言 |
|---|---|---|
| P040 [VGGT](https://github.com/facebookresearch/vggt) | CUDA，限制视图数/分辨率。读 `vggt/models` 的聚合器、相机和点图输出。 | 官方多图推理例。验证视图数、有效点比例和相机矩阵，记录尺度约束。非重叠视图作为单独失败样本。 |
| P041 [MASt3R](https://github.com/naver/mast3r) | 核对研究许可、CUDA、DUSt3R 子模块与 checkpoint。读 `mast3r/model.py` 和近邻匹配。 | 官方两视图匹配/重建。核对匹配索引、坐标越界比例、几何残差。在无有效匹配时产生清楚的结果状态。 |

#### W11 · 视觉特征、里程计与回环

保存同纹理重拍和公开序列结果。轨迹有真值时统一评估约定并计算 ATE/RPE。

| 项目与上游仓库 | 环境与源码定位 | 官方案例与自动化断言 |
|---|---|---|
| P044 [DINOv3](https://github.com/facebookresearch/dinov3) | 按官方模型访问条款取小模型。读 `dinov3/models`、hub/预处理、patch token。 | 官方特征提取和同图裁剪对照。断言 patch 网格与输入/patch 尺寸一致，记录近邻检索或余弦相似度。 |
| P045 [ORB-SLAM3](https://github.com/UZ-SLAMLab/ORB_SLAM3) | 旧依赖隔离，OpenCV/Pangolin 与上游匹配。读 `src/Tracking.cc`、LocalMapping、LoopClosing。 | 官方 EuRoC 或 TUM-VI 小序列。检查轨迹时间戳、已跟踪段和丢失恢复。按单目/米制对齐方式报告 ATE/RPE。 |

#### W12 · 图优化与 GPU 三维建图

统一 TF、相机内参和时间戳。输出可读地图、覆盖、未知空间和处理延迟。

| 项目与上游仓库 | 环境与源码定位 | 官方案例与自动化断言 |
|---|---|---|
| P046 [RTAB-Map](https://github.com/introlab/rtabmap) | C++ 核心或配套 `rtabmap_ros`（附加依赖）。读 `corelib` 里程计、Memory 与回环。 | 官方数据库回放或 RGB-D 示例。保留地图、回环计数和 odom/TF，缺少变换时测试可定位的诊断。 |
| P048 [nvblox](https://github.com/nvidia-isaac/nvblox) | CUDA 与官方兼容 C++/ROS 2 后端。读 mapper、TSDF/ESDF integrator 与 voxel 层。 | 官方示例或配套 Isaac ROS 数据包，核对体素尺寸和有效更新数。未知区域应有独立状态，记录延迟和显存。 |

#### W13 · MJCF 与 MDP

按 Menagerie → Playground。提交拓扑和关节表，固定 seed 做 reset/step 与接触检查。

| 项目与上游仓库 | 环境与源码定位 | 官方案例与自动化断言 |
|---|---|---|
| P019 [MuJoCo Menagerie](https://github.com/google-deepmind/mujoco_menagerie) | 独立 MuJoCo 与 MJCF assets。读 `unitree_g1/scene.xml`、include/default、actuator。 | 官方模型加载例，使用无界面加载和步进。断言关节数、输入维度、有限状态和时间推进。 |
| P018 [MuJoCo Playground](https://github.com/google-deepmind/mujoco_playground) | 按 release 锁 JAX、MuJoCo、MJX/Warp 后端。读 registry、locomotion、reset/step。 | 官方单任务短 rollout。核对 observation/action shape、固定种子和 done。记录物理步长与控制步长。 |

#### W14 · 并行仿真与 PPO

小规模训练。保存 reward、观测/动作、loss 与 checkpoint 重载证据。

| 项目与上游仓库 | 环境与源码定位 | 官方案例与自动化断言 |
|---|---|---|
| P017 [Isaac Lab](https://github.com/isaac-sim/IsaacLab) | 按 release 配置 Newton 或 Isaac Sim，核验 RTX 后端。读 `source/isaaclab` 的 manager 及任务注册。 | 官方 Cartpole 最小任务先验环境，再做短训练和重载。检查实际步数、有限奖励/损失和 checkpoint。 |
| P020 [Legged Gym](https://github.com/leggedrobotics/legged_gym) | 旧 Isaac Gym、Python 与 RSL-RL 锁在获准的隔离环境。读 `legged_robot.py` 与 `task_registry.py`。 | 官方单任务训练/回放短例。核对观测、动作及 episode 重置。驱动或旧二进制不兼容时保留实测阻塞。 |

#### W15 · 步态及 Sim2Sim

按官方仿真样例核对关节索引、控制周期和动作范围。记录短轨迹与重置。

| 项目与上游仓库 | 环境与源码定位 | 官方案例与自动化断言 |
|---|---|---|
| P021 [Unitree RL Gym](https://github.com/unitreerobotics/unitree_rl_gym) | 旧训练栈或官方 MuJoCo 回放栈。读 `legged_gym/envs`、`deploy/deploy_mujoco`。 | 用官方 MuJoCo 回放和获许可策略，检查关节顺序、动作尺度、控制周期。设备接口不参与运行。 |
| P022 [Humanoid Gym](https://github.com/roboterax/humanoid-gym) | 按上游版本隔离 Isaac Gym 与 MuJoCo。读 `humanoid/envs` 的相位、接触与奖励。 | 官方 sim-to-sim 或策略回放例。检查步长、模型关节数量及动作边界，记录跌倒或重置条件。 |

#### W16 · 任务 benchmark 与模仿数据

对齐任务、seed 和参考轨迹，比较完成/终止判据、失败次数及跟踪误差。

| 项目与上游仓库 | 环境与源码定位 | 官方案例与自动化断言 |
|---|---|---|
| P023 [HumanoidBench](https://github.com/carlosferrazza/humanoid-bench) | MuJoCo 环境和官方任务资源。读 `humanoid_bench` 的 env、assets、任务注册。 | 官方选一个小任务 reset + step。检查观测字段、action space、terminated/truncated 与成功判据。 |
| P024 [LocoMuJoCo](https://github.com/robfiras/loco-mujoco) | 锁 MuJoCo 和配套轨迹版本。读 `loco_mujoco` 的 trajectory、环境和 reward。 | 官方最小环境或参考轨迹例。检验时间索引与插值边界、轨迹长度与机型一致，报告跟踪误差。 |

#### W17 · 动作重定向与参考跟踪

只用获许可的样本，统一米、时间步和旋转约定，提交两侧关节映射与误差。

| 项目与上游仓库 | 环境与源码定位 | 官方案例与自动化断言 |
|---|---|---|
| P025 [GMR](https://github.com/YanjieZe/GMR) | MuJoCo/IK 环境和授权动作数据。读 `general_motion_retargeting`、映射配置与脚本。 | 官方短动作重定向。验证 root 对齐、关节范围、输出帧长度。缺关节映射时显式报错。 |
| P026 [PHC](https://github.com/ZhengyiLuo/PHC) | 按指定版本锁旧 Isaac Gym 和动作库。读 `phc/env/tasks`、reference state 和恢复分支。 | 官方获准 checkpoint 的仿真回放。核对参考帧对齐、关节误差和 episode 超时。资产未获授权时运行已允许的独立库测试。 |

#### W18 · 残差动力学与教师/学生观测

复现最小单段样本，分别记录仿真条件、跟踪误差和是否依赖特权信息。

| 项目与上游仓库 | 环境与源码定位 | 官方案例与自动化断言 |
|---|---|---|
| P027 [ASAP](https://github.com/LeCAR-Lab/ASAP) | 锁仿真后端、预训练权重与差异数据。读 tracking 环境、残差模块及训练配置。 | 按官方提供的仿真回放或离线示例，验证参考输出与残差输出维度。比较同输入 baseline 与残差结果。 |
| P028 [Human2Humanoid](https://github.com/LeCAR-Lab/human2humanoid) | 旧仿真后端隔离。读 play/train 配置、动作库、teacher/student 观测。 | 用获准样本做官方仿真回放。断言 student 的公共观测接口，有限动作和重置逻辑可复现。 |

#### W19 · 人形全身控制与训练运行器

只用公开测试场景。提交任务配置、动作模式对照及相同种子的资源和结果。

| 项目与上游仓库 | 环境与源码定位 | 官方案例与自动化断言 |
|---|---|---|
| P029 [HOVER](https://github.com/NVlabs/HOVER) | 选择官方对应 Isaac Lab 和模型许可。读任务注册、控制指令编码、动作与回放。 | 官方仿真小回放。核对不同模式的输入字段和动作边界。非法模式进入可观察错误状态。 |
| P030 [Holosoma](https://github.com/amazon-far/holosoma) | 锁一个官方支持后端与推理包。读 `src/holosoma` 的环境适配、训练和推理入口。 | 官方最短训练或回放例。验证配置 schema、固定 seed、有限轨迹及 checkpoint 加载。 |

#### W20 · VLA 输入输出与 SDK 只读通信

输出 VLA 与 SDK 的接口对照。模型动作以仿真、离线张量或记录输出结束。

| 项目与上游仓库 | 环境与源码定位 | 官方案例与自动化断言 |
|---|---|---|
| P031 [Isaac GR00T](https://github.com/NVIDIA/Isaac-GR00T) | 核对 VLA 版本、模组/模型许可和显存预算。读 `gr00t`、`examples` 的输入 transform 和 action chunk。 | 官方离线样本推理。检查 embodiment、shape、归一化和动作步长。记录最小官方模型是否能完整运行。 |
| P032 [Unitree SDK2](https://github.com/unitreerobotics/unitree_sdk2) | SDK/C++ 隔离构建，核对 DDS 版本。读 `include`、`example` 的消息与订阅。 | 运行官方编译测试与文档支持的 loopback 或仿真只读订阅。校验消息 schema、收到的时间戳和超时结果。 |

#### W21 · PX4 和地面站虚拟联动

只在虚拟网络复现。保存 SITL 日志、本地心跳、车辆状态和时序曲线。

| 项目与上游仓库 | 环境与源码定位 | 官方案例与自动化断言 |
|---|---|---|
| P001 [PX4-Autopilot](https://github.com/PX4/PX4-Autopilot) | 锁 PX4 与该版 Gazebo。读 `src/modules/ekf2` 和位置控制、状态消息路径。 | 官方 Gazebo SITL 模型启动（支持时 `make px4_sitl gz_x500`）。断言仿真心跳、单调时钟和日志可解析。 [PX4 Gazebo 仿真指南](https://docs.px4.io/main/en/sim_gazebo_gz/) |
| P010 [QGroundControl](https://github.com/mavlink/qgroundcontrol) | 锁官方 Qt/CMake 或对应发布包。读 Vehicle、FactSystem、MAVLink 和 QML。 | 官方本机 SITL 连接，仅观察车辆与遥测页。CI 中对选定消息跑解析/状态单测，核对断开后状态。 |

#### W22 · ArduPilot 和 MAVSDK 只读遥测

同一虚拟场景做第二套飞控对照。用本地日志或本机连接验证心跳、超时与恢复。

| 项目与上游仓库 | 环境与源码定位 | 官方案例与自动化断言 |
|---|---|---|
| P002 [ArduPilot](https://github.com/ArduPilot/ardupilot) | 官方 SITL 工具链及单独 Python 环境。读 ArduCopter mode、`AP_NavEKF3`、SITL 接口。 | 按官方 `sim_vehicle.py` 启动本地 Copter SITL，采集只读遥测。测试状态消息与时钟。 [ArduPilot SITL 指南](https://ardupilot.org/dev/docs/using-sitl-for-ardupilot-testing.html) |
| P011 [MAVSDK](https://github.com/mavlink/MAVSDK) | 优先对齐 C++ SDK 与相应绑定版本。读 telemetry、System 发现及超时回调。 | 官方 telemetry 示例接本机 SITL。断言位置/状态样本数和时间顺序，关闭虚拟源后超时可检测。 |

#### W23 · 飞控固件的离线测试

比较手动模式与导航状态。保留固件工具链、构建或单元测试、时序和失效证据。

| 项目与上游仓库 | 环境与源码定位 | 官方案例与自动化断言 |
|---|---|---|
| P003 [Betaflight](https://github.com/betaflight/betaflight) | 按官方构建工具链。读 `src/main/flight` 的 PID/滤波、调度和状态。 | 跑上游主机单测；如选定版本提供官方模拟，单独核验。记录编译目标及过滤/调度的可重复断言。 |
| P004 [INAV](https://github.com/iNavFlight/inav) | 锁官方嵌入式工具链和构建目标。读 `src/main/navigation`、状态机和控制入口。 | 运行该 release 的主机导航测试或官方编译目标。检查状态转换和超时，固件仅归档构建结果。 |

#### W24 · 微控制器调度和资源

以官方构建及主机测试为先，记录任务周期、镜像大小、环形缓冲与越界。

| 项目与上游仓库 | 环境与源码定位 | 官方案例与自动化断言 |
|---|---|---|
| P005 [Crazyflie Firmware](https://github.com/bitcraze/crazyflie-firmware) | 独立 GCC ARM 工具链与上游主机测试。读 stabilizer、估计器和 `src/drivers`。 | 官方主机单测与所选例程编译，核对输入边界或周期数。保存构建日志与产物字节数。 |
| P006 [ESP-Drone](https://github.com/espressif/esp-drone) | 用对应 ESP-IDF 版本和工具链。读 `main`、`components` 的 FreeRTOS 任务和 IMU 路径。 | 官方 `idf.py build` 对应板级目标。验证镜像、分区足量和编译日志。控制功能以课程模拟和源码分析分别记录。 |

#### W25 · 遥控协议与通道映射

使用离线配置与合成通道。提交边界值、通道映射和失去输入的测试结果。

| 项目与上游仓库 | 环境与源码定位 | 官方案例与自动化断言 |
|---|---|---|
| P007 [ExpressLRS](https://github.com/ExpressLRS/ExpressLRS) | 专用 PlatformIO 环境，读官方目标配置、CRSF 解析与健康统计。 | 运行官方构建或版本内主机测试，使用本地离线输入核对配置和遥测状态判据。 |
| P008 [EdgeTX](https://github.com/EdgeTX/edgetx) | 官方本地模拟器或固件构建栈。读 `radio/src` 的 inputs/mixer/output。 | 官方 radio simulator 的静态模型。断言输入顺序、端点和被限幅的输出。保存模拟器版本及配置。 |

#### W26 · 视频传输与历史仿真

使用本地视频或虚拟传感器，记录时间戳、解码帧数和缺帧。

| 项目与上游仓库 | 环境与源码定位 | 官方案例与自动化断言 |
|---|---|---|
| P009 [OpenHD](https://github.com/OpenHD/OpenHD) | 官方构建依赖隔离，核对视频/GStreamer 组件。读 video、telemetry、帧队列。 | 用官方离线组件测试或本地视频解码。验证帧时间单调和失帧统计。网络/硬件实跑记录为单独的受限项。 |
| P013 [AirSim](https://github.com/microsoft/AirSim) | 使用上游兼容 Unreal 和旧 Python client 的隔离环境。读 AirLib、Unreal、PythonClient。 | 官方 Blocks 或等价版本场景内取一组相机帧。断言尺寸、时间戳和坐标约定，另报旧工具链阻塞。 |

#### W27 · 虚拟飞行任务和四旋翼模型控制

本地虚拟悬停/基准轨迹或上游日志回放，使用相同窗口统计误差与终止。

| 项目与上游仓库 | 环境与源码定位 | 官方案例与自动化断言 |
|---|---|---|
| P012 [Gym-PyBullet-Drones](https://github.com/learnsyslab/gym-pybullet-drones) | PyBullet/Gymnasium 版本隔离。读 `gym_pybullet_drones/envs`、PID 例程、动作缩放。 | 官方 PID 示例在 DIRECT 模式跑短悬停。检查 step 数、有限误差、时间步与终止条件。 |
| P016 [Agilicious](https://github.com/uzh-rpg/agilicious) | 按上游兼容 ROS/仿真环境。读 `agilib` estimator/controller/simulator 和 ROS 包。 | 官方虚拟闭环例或允许的日志回放。测参考与实际轨迹偏差、时序和限幅，阻塞时保存核心单测。 |

#### W28 · 虚拟轨迹优化与失败处理

用固定虚拟地图和种子，对照路径长度、平滑度、最小间距和规划失败。

| 项目与上游仓库 | 环境与源码定位 | 官方案例与自动化断言 |
|---|---|---|
| P014 [Fast-Planner](https://github.com/HKUST-Aerial-Robotics/Fast-Planner) | 旧 ROS 环境隔离。读 `fast_planner` 的地图、路径搜索与 B 样条。 | 官方虚拟地图样例。核对轨迹连续、占据区检查和无可行路径的终止状态。 |
| P015 [EGO-Planner-Swarm](https://github.com/ZJU-FAST-Lab/ego-planner-swarm) | 按官方 ROS 工作空间构建，仅运行本机虚拟场景。读 replanning FSM 和代价项。 | 官方虚拟多机例。断言时钟一致、规划超时可见、日志能识别虚拟冲突与重规划。 |

#### W29 · 唤醒词和语音端点

固定授权语音、静音和噪声样本。记录 FAR/FRR、端点误差、采样率和输入时长。

| 项目与上游仓库 | 环境与源码定位 | 官方案例与自动化断言 |
|---|---|---|
| P049 [openWakeWord](https://github.com/dscripka/openWakeWord) | CPU ONNX/TFLite 按版本部署。读 `openwakeword/model.py` 的 buffer 和评分逻辑。 | 用官方 WAV 推理例。正例/近似词/纯噪声成组验证，报告误唤醒和漏唤醒。英文预训练词适用范围单列。 |
| P050 [Silero VAD](https://github.com/snakers4/silero-vad) | CPU PyTorch 或 ONNX。读 `src/silero_vad` 的 `get_speech_timestamps` 和流式迭代。 | 官方 WAV 片段例，验证多语段、空输入、边界与流式重置，记录起止时间。 |

#### W30 · 中文 ASR 与 CTranslate2

相同有转写的短音频集和文本规范化规则，对照 CER、关键数字、RTF 和 GPU 峰值。

| 项目与上游仓库 | 环境与源码定位 | 官方案例与自动化断言 |
|---|---|---|
| P051 [Whisper](https://github.com/openai/whisper) | 独立 PyTorch/FFmpeg，先 tiny/base。读 `whisper/transcribe.py`、切窗和 tokenizer。 | 官方 `transcribe` 用中文短 WAV，验证时间戳、非空文本和数字，静音单独作为对照。 |
| P053 [faster-whisper](https://github.com/SYSTRAN/faster-whisper) | CPU int8 作起点，GPU 按 CTranslate2/CUDA 矩阵。读 `faster_whisper/transcribe.py` 的 segments 生成器。 | 官方 `WhisperModel.transcribe`，消费生成器后计时，并核验 VAD 开关、时间戳和 CER。 |

#### W31 · 本地 C++/ONNX 与流式

同文件、同真值。记录端点、首次分段延迟、实时率和内存。

| 项目与上游仓库 | 环境与源码定位 | 官方案例与自动化断言 |
|---|---|---|
| P052 [whisper.cpp](https://github.com/ggml-org/whisper.cpp) | 独立 CMake/ggml，锁 GGML 模型资产。读 `include/whisper.h`、CLI 及分段生成。 | 官方 `whisper-cli` 用 WAV 测一次 CPU 推理和 JSON 输出，核对起止合法、并发线程和静音结果。 |
| P054 [sherpa-onnx](https://github.com/k2-fsa/sherpa-onnx) | 锁 ONNX Runtime 和官方离线/流式模型。读 C API、`csrc` recognizer 与 examples。 | 选官方中文短音频示例。验证固定尺寸帧、端点、样本率错误和停止时最后一段刷出。 |

#### W32 · 本地量化 LLM

用许可允许且量化版本明确的模型。同一中文固定问题，记录 TTFT、token/s、超时与无效输入。

| 项目与上游仓库 | 环境与源码定位 | 官方案例与自动化断言 |
|---|---|---|
| P055 [Ollama](https://github.com/ollama/ollama) | Go/官方发布包和模型分开锁，服务限本机。读 `server`、`api`、runner 调度。 | 运行官方本机 `/api/chat` 示例。检查响应帧、结束标记和超时，保存模型 digest 及上下文。 |
| P056 [llama.cpp](https://github.com/ggml-org/llama.cpp) | 官方 CMake CPU 或 CUDA。读 `include/llama.h`、sampling、KV cache 和 CLI。 | 用官方 `llama-cli` 或 loopback server 跑小 GGUF，验证有限 token、退出码和坏模型路径错误。 |

#### W33 · 轻量 TTS 与发音

先确认选定版本有可用中文声线，归档许可、采样率、发音检查及 RTF。中文声线缺失时独立记作受限。

| 项目与上游仓库 | 环境与源码定位 | 官方案例与自动化断言 |
|---|---|---|
| P058 [Piper](https://github.com/OHF-Voice/piper1-gpl) | CPU ONNX，使用 OHF-Voice 版本支持的声线。读 Python CLI、phonemizer 和 voice。 | 官方文本转 WAV。验文件长度、采样率和空输入行为。没有许可兼容的中文声线时用允许的预置语言，中文验收留待补跑。 |
| P059 [Kokoro](https://github.com/hexgrad/kokoro) | 按官方模型和所选语言安装其 G2P。读 `kokoro/pipeline.py` 到合成模型。 | 官方 KPipeline 短句例。断言音频非空、采样率及分段顺序，核查单位和数字发音。 |

#### W34 · 表现力 TTS 和多语言

使用许可范围内的预置声音和固定短句，测 RTF、峰值显存、输出有效性。

| 项目与上游仓库 | 环境与源码定位 | 官方案例与自动化断言 |
|---|---|---|
| P057 [Chatterbox](https://github.com/resemble-ai/chatterbox) | 按 release 锁 PyTorch、模型和语言资产。读 `src/chatterbox` 的生成与输出接口。 | 官方预置声音例。检查输出声道、采样率和可播放，记录长输入限制并测空文本。 |
| P060 [Fish Speech](https://github.com/fishaudio/fish-speech) | 匹配所选代际的代码、模型许可及 CUDA 环境。读语义 token、codec 与工具入口。 | 官方短文本例使用允许的预置声线。检查 PCM 有限、样本数和首包延迟。硬件和授权不符时单独记录。 |

#### W35 · 全双工实时与打断

用固定的本地输入波形、测试间或组件夹具统计首音频、取消时延和残留帧。

| 项目与上游仓库 | 环境与源码定位 | 官方案例与自动化断言 |
|---|---|---|
| P061 [Moshi](https://github.com/kyutai-labs/moshi) | 锁 PyTorch/Mimi/模型，确认单卡可用预算。读 `moshi` 的流式状态、编解码和 server。 | 官方本机短音频/流示例。测帧连续性、首帧与取消后停止。若整模超预算，单跑官方 codec 例，分别记状态。 |
| P062 [Pipecat](https://github.com/pipecat-ai/pipecat) | 分离本地传输、语音与模型 provider。读 frames、processors、pipeline。 | 从官方最小 pipeline 例做同机夹具。断言 frame 顺序、取消事件与队列排空。 |
| P075 [LiveKit Agents](https://github.com/livekit/agents) | 独立本机 LiveKit 测试间或官方测试工具，锁 SDK/插件。读 AgentSession、worker、examples。 | 官方本地代理会话或测试框架，使用自有样本。检查启动、回合结束和取消后的状态。 |

#### W36 · 文件语音链路与仿真对话

记录语音到文本/音频时序、识别失败、打断与设备状态。硬件端只用仿真或只读状态。

| 项目与上游仓库 | 环境与源码定位 | 官方案例与自动化断言 |
|---|---|---|
| P063 [Hugging Face speech-to-speech](https://github.com/huggingface/speech-to-speech) | 按 release 锁各组件模型或文档支持的本地后端。读 pipeline、handlers、协议/取消。 | 官方本地文件或短流配置。检查音频到文本再到音频的事件顺序、端到端延迟和超时。 |
| P064 [Reachy Mini Conversation App](https://github.com/pollen-robotics/reachy_mini_conversation_app) | 按版本使用模拟器或 mock 的设备状态和本地语音后端。读 app 入口、音频循环与工具约束。 | 官方支持的模拟对话入口，采用只读状态。断言设备缺失与取消可判定。实体机器人能力另记。 |

#### W37 · 工具编排、状态图与规范

用同一合成工具数据。提交 schema、工作流状态转移与初始化文件差异。

| 项目与上游仓库 | 环境与源码定位 | 官方案例与自动化断言 |
|---|---|---|
| P065 [OpenAI Agents SDK](https://github.com/openai/openai-agents-python) | 锁 Python SDK 和官方测试版本。读 `src/agents` 的 Runner、工具 schema 与交接。 | 运行官方工具示例结构，使用测试模型/受控 provider。验证工具参数、终止条件和缺字段错误。 |
| P066 [LangGraph](https://github.com/langchain-ai/langgraph) | 隔离 Python 与 checkpointer。读 `libs/langgraph` 的状态图和执行器。 | 官方最小 graph 或 interrupt/resume 例。检查状态合并、恢复点与重复请求结果。 |
| P067 [GitHub Spec Kit](https://github.com/github/spec-kit) | 用官方 Python/uv 版本，在工作区内的独立样本目录运行。读 CLI、templates、scripts。 | 官方 `specify init` 的锁定版入口。检查生成文件集与一致性，扫描模板里的配置和意外网络动作。 |

#### W38 · 可优化提示、角色编排与文档提取

项目顺序 P068、P069、P070。用训练/留出小样本和自有页面，归档输入与指标。

| 项目与上游仓库 | 环境与源码定位 | 官方案例与自动化断言 |
|---|---|---|
| P068 [DSPy](https://github.com/stanfordnlp/dspy) | 锁 Python、模型适配器与版本。读 signatures、predict、evaluate 和 optimizer。 | 官方最小模块与评价例，用固定样本/本机模型。分离优化集与测试集，核对指标计算和失败输出。 |
| P069 [CrewAI](https://github.com/crewAIInc/crewAI) | 按仓库布局锁 Python 依赖。读 crew、task、flow 与 tools。 | 官方最小 Flow 或 Crew 例，用固定无副作用工具。检查状态交接和委托失败时能停止。 |
| P070 [Firecrawl](https://github.com/firecrawl/firecrawl) | 按版本部署隔离的本地服务和浏览器。读 API、队列和 Markdown 抽取。 | 官方单页 scrape，用服务允许访问的自有测试站。检查正文、标题、时间限额和失败回执，保留访问策略。 |

#### W39 · 网页、PDF 与 OCR

使用相同自有/授权网页和文档，固定参考文本与表格，报告结构保留、引用与 OCR 误差。

| 项目与上游仓库 | 环境与源码定位 | 官方案例与自动化断言 |
|---|---|---|
| P071 [Crawl4AI](https://github.com/unclecode/crawl4ai) | 锁 Python/Playwright 浏览器。读 async crawler、清洗和 Markdown 生成器。 | 官方 `arun` 单页例接本地自有页面。断言正文、重复链接处理和超时。 |
| P072 [MarkItDown](https://github.com/microsoft/markitdown) | 按需选格式依赖。读 `packages/markitdown` 的文件类型转换器与 CLI。 | 官方 CLI 转自有 DOCX/PDF 或 HTML。检查标题/表格保留与未知格式错误。 |
| P073 [Docling](https://github.com/docling-project/docling) | 独立 CPU 环境和许可允许的模型资产。读 `docling/document_converter.py`、pipeline、backend。 | 官方 PDF to Markdown/JSON；核对页数、表格结构与坏 PDF 错误。 |
| P074 [PaddleOCR](https://github.com/PaddlePaddle/PaddleOCR) | 区分 PaddlePaddle CPU/GPU 与 OCR 模型代际。读 `paddleocr` pipeline、识别及检测配置。 | 官方小型中文 OCR 例。同一张样图验文字、框、顺序和 CER，记录空白页或无文本结果。 |

#### W40 · 向量检索与过滤

使用相同固定向量和 ID、指定距离度量、两种命名空间。提交 Recall@k、p95 和过滤正确性。

| 项目与上游仓库 | 环境与源码定位 | 官方案例与自动化断言 |
|---|---|---|
| P085 [Chroma](https://github.com/chroma-core/chroma) | Python 本地持久化或独立服务。读 client/collection 和 Rust 索引。 | 官方 collection add/query，使用显式固定向量。断言 top-k、metadata 过滤、两集合隔离与重启后记录。 |
| P086 [Qdrant](https://github.com/qdrant/qdrant) | 锁本机 Qdrant 镜像摘要。读 `lib/segment`、collection 与 REST schema。 | 官方本机 quickstart 做建集合、upsert/query。核对 top-k、过滤、一致向量维度与服务重启。 |

#### W41 · 时间事实和记忆

同一合成事件序列和用户 ID，验证更新、去重、过期、删除和来源查询。

| 项目与上游仓库 | 环境与源码定位 | 官方案例与自动化断言 |
|---|---|---|
| P082 [Graphiti](https://github.com/getzep/graphiti) | 锁图数据库版本和本地/测试模型接口。读 episode、节点边与 search。 | 官方 quickstart 添加两条前后矛盾的虚拟事实，断言按时间查询的事实及来源，检查缺时间错误。 |
| P083 [Cognee](https://github.com/topoteretes/cognee) | 隔离向量/图后端与模型配置。读 ingestion、cognify、search。 | 官方最小 `add` → `cognify` → `search` 或所选版本等价入口。检查来源、重复数据和命名空间。 |
| P084 [Mem0](https://github.com/mem0ai/mem0) | 锁本地存储、模型或官方测试夹具。读 `mem0/memory` 与向量/LLM 适配器。 | 官方 add/search/update/delete 样例。双用户测试越界查询无结果，删除后检索及冷启动结果一致。 |

#### W42 · 浏览器抽取与页面测试

目标为自建小站、固定只读页面和域名。检查正确抽取、导航失败、回执与授权范围。

| 项目与上游仓库 | 环境与源码定位 | 官方案例与自动化断言 |
|---|---|---|
| P076 [Browser Use](https://github.com/browser-use/browser-use) | 专用浏览器 profile，选受支持本地/测试模型。读 session、DOM 和任务终止。 | 只读打开自建商品页取标题/价签，限制域和步数。测试页面缺字段和关闭浏览器。有不可控动作的入口转为组件测试。 |
| P077 [Playwright MCP](https://github.com/microsoft/playwright-mcp) | 锁官方 Node 与浏览器依赖。读工具 schema、browser/context 与 snapshot。 | 启动本机官方 MCP，列工具并取得自建页 snapshot。检查标题，验证域限制、超时及 session 清理。 |
| P078 [Stagehand](https://github.com/browserbase/stagehand) | 独立 Node/浏览器和测试 provider。读 SDK、extract/observe、schema。 | 官方结构化 extract 接自建静态页。断言 schema、可选项缺失和关闭浏览器状态。 |

#### W43 · 桌面、移动与 GitHub 工具

只读自建界面、模拟器和明确授权的测试数据。比较 UI 与 API，验证错误处理和会话回收。

| 项目与上游仓库 | 环境与源码定位 | 官方案例与自动化断言 |
|---|---|---|
| P079 [CUA](https://github.com/trycua/cua) | 本机隔离桌面/VM 或 SDK 夹具。读 driver、sandbox 和截图/观察结构。 | 官方截图例用课程自建桌面，校验尺寸和本地回执。桌面不可用则保留与 SDK 输入输出相关的上游单测。 |
| P080 [Mobile MCP](https://github.com/mobile-next/mobile-mcp) | 使用可恢复的 Android 模拟器实例，匹配 Node 与 ADB。读 adapter、设备发现、UI 树。 | 官方只读 tools 获取自建界面的树或截图。核对设备 ID、元素文本和断开设备时的错误。 |
| P081 [GitHub MCP Server](https://github.com/github/github-mcp-server) | 隔离 Go 或官方镜像，最低权限与只读工具集。读 server、toolsets 和分页。 | 用本地测试夹具或明确授权的测试仓库只读列出元信息。验证写工具不可调用、权限拒绝日志已脱敏。 |

#### W44 · 隔离、秘密扫描与输入输出护栏

使用合成数据与无外部副作用的夹具，测允许、拒绝、误拒和脱敏记录。

| 项目与上游仓库 | 环境与源码定位 | 官方案例与自动化断言 |
|---|---|---|
| P087 [E2B](https://github.com/e2b-dev/E2B) | 锁 Python/TypeScript SDK；托管运行只使用获授权账户，先做本地 SDK 夹具。读创建、命令、超时与关闭。 | 官方 hello sandbox 如果资源可用，仅运行无副作用测试。验证输入、时限和会话关闭。无服务授权时单记 SDK 测试。 |
| P088 [Garak](https://github.com/NVIDIA/garak) | 独立 Python，读报告格式、检测器和上游单元测试。 | 执行上游报告解析或检测器的良性单元测试，使用固定合成输出。验证报告结构和正负判定。扫描任务仅作为源码与接口研读。 |
| P089 [Promptfoo](https://github.com/promptfoo/promptfoo) | 独立 Node，用本地固定响应 provider。读 evaluator、assertions、report。 | 官方 `promptfoo eval` 的基本评测，用合成问答。验证预期通过、预期失败、非零退出和报告指标。 |
| P090 [Gitleaks](https://github.com/gitleaks/gitleaks) | 官方 Go 构建或发布版，读规则、sources 与报告。 | 对课内合成 Git 库用官方本地 secret 扫描入口，检出无效测试样例并输出脱敏报告。另用空夹具验证误报。 |
| P091 [OpenAI Guardrails Python](https://github.com/openai/openai-guardrails-python) | 隔离 Python 与测试提供方。读检查注册、配置、tripwire 和示例。 | 官方校验样例用固定合成输入，核对有效数据通过、无效数据拒绝和错误记录。 |

#### W45 · 可恢复执行和幂等

同一业务键两次投递，模拟 worker 重启和取消。验证只产生一次模拟账本写入。

| 项目与上游仓库 | 环境与源码定位 | 官方案例与自动化断言 |
|---|---|---|
| P092 [Temporal](https://github.com/temporalio/temporal) | 独立本机 dev server 与官方 SDK 对应版本。读 history、matching、workflow 与 activity。 | 官方 hello workflow 启动本地 worker。测试重试、重启恢复、幂等键和历史事件序列。 |
| P093 [Trigger.dev](https://github.com/triggerdotdev/trigger.dev) | 按锁定版本使用 Node/官方本地开发或已准许的自托管栈。读 SDK、worker、run/retry。 | 官方最小后台任务。测试固定任务重试、取消和重复任务只产生一个回执。涉及托管资源时标出所缺授权。 |

#### W46 · 服务部署与健康监控

使用可恢复的本机测试服务，归档部署、断开、恢复、回滚日志和停止方式。

| 项目与上游仓库 | 环境与源码定位 | 官方案例与自动化断言 |
|---|---|---|
| P094 [Coolify](https://github.com/coollabsio/coolify) | 只在获授权、独立的本地测试 VM 使用官方安装方式，VM 磁盘可在工作区内。读 `app` 的部署、job 和日志链路。 | 官方 hello app 部署、状态检查、回滚。缺少独立 VM 时保留部署设计与上游测试，留出正式运行阻塞。 [Coolify 安装说明](https://coolify.io/docs/get-started/installation) |
| P095 [Uptime Kuma](https://github.com/louislam/uptime-kuma) | 锁官方容器摘要或 Node 版本，私有本地数据卷。读 `server` 里的 monitor、heartbeat、notification。 | 官方 HTTP monitor 盯本地样本站。模拟短暂停机、恢复和容器重启，核对三段时间及监控配置持久化。 |

### W47 · 模拟工位综合练习

- [ ] 先跑课程 `tools/run_all.py --week 47`，将附件结果放在课程日志。
- [ ] 在 `integration/W47/` 取已在本轮通过的视觉、语音与工作流组件，用一段授权离线数据或合成事件作摄入。逐个事件记录 `task_id`、`event_id`、`timestamp`、`frame_id`、测量来源、置信区间/有效标记和模拟回执。位姿统一约定米、弧度、坐标方向与时间基。
- [ ] 从固定输入获得对象候选，产生模拟工位的状态转移，模拟回执到达后更新账本，再从同一账本生成文字或授权语音报告。工具的可见范围限制在该实验的只读状态。证据必须可将报告中的数字追溯到事件与原始观测。
- [ ] 把正常、重复事件、回执超时、过期/低置信观测写进 `integration/W47/tests/`。正常路径断言账本与报告一致，重复事件只产生一次计数，缺回执状态停留在等待或超时。只用仿真回执和虚拟设备。
- [ ] 周报记录使用的具体 P 编号、commit、运行模式、实际成功率和失败数；另存代表性的输入与输出样本，路径均在工作区。

### W48 · 回归、盲测和交付

- [ ] 先跑附件 `tools/run_all.py --week 48`，再在已审核的输入上运行完整离线验证。用该节代码补跑仍满足前置的仓库，复用原 commit/环境/输入，刷新结果。W47 适配层全程仿真。
- [ ] 用未参与调参的固定样本进行盲测。注入时间戳倒序、输入缺失、模型进程超时、重复回执、向量检索空结果与服务重启，验证可恢复性和证据完整性。只对本次启动的测试进程停止或恢复。
- [ ] 汇总 `reports/final.md` 和 `reports/status.tsv`。按 95 个项目统计获取、环境、分析、官方案例、上游测试、自有自动化的实际数量，并单列 CPU、GPU、仿真、模拟夹具和阻塞范围。记录 48 份周报是否齐备，列出阻塞原因、最后一次命令与证据和所需前置。
- [ ] 从新进程再运行 1 个视觉、1 个仿真、1 个服务/Agent 的真实案例和 W47/W48 的关键回归，用相同锁验明结果。保留命令、退出码、指标、输出和可重跑路径。课程与上游测试需要单独报数。

以下脚本可直接在 `allWorks` 生成项目验收表。它给出全部 95 行，检查每个已通过项是否有实存证据。`完整通过` 意味着按手册门槛完成。未完成时仍生成汇总表，返回非零以便自动化触发复核。如需保留前一版汇总，先归档它。

```bash
cd /media/ps/lanyuebot/ThirdWorks/allWorks || exit 2
python3 - <<'PY'
import csv
import json
import re
from collections import Counter
from pathlib import Path

root = Path.cwd()
fields = ("checkout", "environment", "analysis", "official", "upstream_tests", "automation")
states = {"pending", "passed", "failed", "blocked"}
with (root / "state/queue.tsv").open(encoding="utf-8") as queue:
    rows = list(csv.DictReader(queue, delimiter="\t"))
assert len(rows) == len({row["project"] for row in rows}) == 95

counts = {field: Counter() for field in fields}
complete = 0
malformed = []
report = root / "reports/status.tsv"
with report.open("w", encoding="utf-8", newline="") as stream:
    writer = csv.writer(stream, delimiter="\t")
    writer.writerow(["week", "project", "commit", *fields, "status_file"])
    for row in rows:
        week, project = row["week"], row["project"]
        path = root / "projects" / week / project / "status.json"
        status = json.loads(path.read_text(encoding="utf-8")) if path.is_file() else {}
        valid = not status or (status.get("week"), status.get("project")) == (week, project)
        for field in fields:
            value = status.get(field, "pending")
            counts[field][value] += 1
            valid &= value in states or (field == "upstream_tests" and value == "not_applicable")
            if value in {"passed", "not_applicable"}:
                evidence = status.get("evidence", {}).get(field, [])
                paths = [(root / name).resolve() for name in evidence]
                valid &= bool(paths) and all(
                    path.is_relative_to(root) and path.is_file() and path.stat().st_size > 0
                    for path in paths
                )
        if status.get("checkout") == "passed":
            valid &= bool(re.fullmatch(r"[0-9a-f]{40}", status.get("commit") or ""))
        if status.get("official") == "passed":
            valid &= status.get("official_mode") in {"cpu", "cuda", "simulator", "local_service"}
        if not valid:
            malformed.append(project)
        eligible = all(status.get(field) == "passed" for field in fields if field != "upstream_tests")
        if valid and eligible and status.get("upstream_tests") in {"passed", "not_applicable"}:
            complete += 1
        writer.writerow([week, project, status.get("commit") or "",
                         *(status.get(field, "pending") for field in fields), path.relative_to(root)])

for field, counter in counts.items():
    print(field, dict(counter))
weekly = sum((root / "reports" / f"W{week:02d}.md").is_file() for week in range(1, 49))
print(f"完整通过 {complete}/95，周报告 {weekly}/48，证据或状态异常 {malformed}")
raise SystemExit(0 if complete == 95 and weekly == 48 and not malformed else 1)
PY
```

最终交付包含 `reports/final.md`、`reports/status.tsv`、48 份周报、每项目的版本锁/源码分析/复现文档、可重跑脚本及对应日志。遇到真正受限的项目，允许提交准确的阶段性台账。将其未完成项留在下一轮队列，重新具备条件后补齐。

## 深度交互

逐一下载 95 个仓库有助于建立完整目录，但学习成果取决于每项是否有可以解释和重放的输入、版本及断言。优先让 W05 的两个 CPU 项把下载、源码、案例、测试、证据走通，再串行推进 GPU 项。这样第一周就能检验路径和报告机制，任何模型下载或旧工具链的阻塞都能定位到具体项目。

建议把“最小官方案例复现”和“训练论文规模、真机集成或生产部署”分别立项。课程附件给出的预估为每周 10–15 小时。先为全部 95 项留出真实证据，再对实际业务相关的视觉几何、SLAM、语音、任务编排和监控做深测。RTX 4090 的 24 GB 可以作为设计预算，实际能跑何种模型、仿真组合与批量需以锁版本后的资源记录为准。

