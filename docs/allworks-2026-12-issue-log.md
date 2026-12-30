# allWorks 月度问题台账

## 2026-12-29

| 时间 | 问题/现象 | 原因/判断 | 解决方法 | 技术手段/涉及文件 | 验证结果 | 状态/后续 |
| --- | --- | --- | --- | --- | --- | --- |
| 17:45:41 | 课程手册的预设工作站与实际环境不同，GPU 无法运行 | 已确认 Ubuntu 22.04.5、PCI 对应 RTX 5080、当前内核没有 NVIDIA 驱动模块 | 按实际解释器和依赖版本推进 CPU 与仿真案例，保留 CUDA 专用项目条件 | [预检](../reports/preflight.md) | nvidia-smi 退出 9，CPU 路线通过实际案例验证 | GPU 案例待驱动与授权后复验 |
| 17:46:05 | OpenCV 虚拟环境的 pip 检查报告了 ROS 包依赖异常 | 已确认宿主 Python 路径传入了 ROS 模块 | 在课程运行器内清除继承的 Python 路径，ROS 课程单独加载 Humble | [运行记录器](../tools/run-check.sh) | 独立环境 pip check 通过 | 已解决 |
| 17:47:34 | OpenCV 默认棋盘角点规格导致无有效帧 | 已确认 bundled 样本实测匹配 9×6，4×6 没检出角点 | 给原版 main 传实际角点尺寸和展开的样本清单 | [失败日志](../runs/W05/P033/20261229T094734Z-official.NxjKGc/stderr.log) · [复现说明](../projects/W05/P033/reproduction.md) | 13 帧，RMS 0.196235113 px，独立复跑一致 | 已解决 |
| 17:58:00 | Depth Pro 权重下载连接两次中断 | 已确认官方服务器支持范围请求，连接中止后已有文件前缀不完整 | 从有效前缀递进下载，逐段核对响应范围后合并 | [续传脚本](../projects/W08/P038/fetch_checkpoint.py) | 最终文件 1,904,446,787 字节，摘要记录，CPU 官方案例通过 | 已解决 |
| 18:08:00 | MuJoCo Playground 原锁文件不满足两条包自身的版本约束 | 已确认原锁引入 mujoco-warp 4.1.0，声明需要至少 4.2.0 | 在独立环境用官方 4.2.0 发行包修正解析结果 | [初次记录](../runs/W13/P018/20261229T100600Z-env.lDny7K/stderr.log) · [修正结果](../runs/W13/P018/20261229T100859Z-env.fEQQEM/stderr.log) | 依赖检查通过，官方 CPU SO101PickCube 短滚动通过 | 已解决 |
| 18:10:04 | Unitree 官方回环发布者出现 free(): invalid pointer | 已确认 ddsc 来自宿主 ROS，ddscxx 来自 SDK 附件 | 在本次实验进程内清除 ROS 动态库路径并使用 SDK 自带的一组 DDS 库 | [失败](../runs/W20/P032/20261229T101004Z-official.SaBF1y/publisher-present/publisher.log) · [隔离入口](../projects/W20/P032/verify.sh) | 两次各收到 5 条消息，无发布者时收到零条 | 已解决 |
| 18:12:02 | RTAB-Map 配置和测试二进制链接先后失败 | 已确认 C++ 标准未传入，后续 CMake 选用了 Conda GTest 引入不兼容的依赖库 | 明确 C++17 与系统 GTest 目录 | [首次构建](../runs/W12/P046/20261229T101109Z-build.bBSWQj/stderr.log) · [最终构建](../runs/W12/P046/20261229T101711Z-build.vQVNO9/exit-code.txt) | 官方公开数据库重放成功，上游 91 项通过 | 可选 g2o 相关 6 项跳过 |
| 18:18:00 | Piper 中文语音启动时缺少 unicode_rbnf，添加中文依赖后继承的 SOCKS 设置仍导致下载失败 | 已确认中文前端使用独立依赖，HTTP 客户端缺少 SOCKS 支持 | 安装官方 zh extra 及 socksio，把语言资源缓存定向到课程目录 | [首轮错误](../runs/W33/P058/20261229T101800Z-official.5cx4Uk/stderr.log) · [再试错误](../runs/W33/P058/20261229T102149Z-official.7jnKxN/stderr.log) | 中文 WAV 22050 Hz、4.296 s，上游 9 项通过 | 已解决 |
| 18:26:58 | W48 留出样本的视觉分数未进入状态机 | 已确认 P035 每个单掩膜的分数序列化为单元素数组 | 在输入适配器内校验并展开为标量 | [最初失败](../runs/W48/20261229T102658Z-holdout.zBPFx2/stderr.log) · [修复复跑](../runs/W48/20261229T102753Z-holdout.0tuGTp/stderr.log) | 独立进程恢复及进程超时 2 项通过 | 已解决 |
| 18:28:17 | Chroma 默认分支所声明的 1.6.0 未能从 PyPI 安装 | 已确认公开 PyPI 当时无该版本 | 从同一上游固定稳定标签 1.5.9 并保留初始源码快照 | [失败日志](../runs/W40/P085/20261229T102817Z-env.Ydbsfk/stderr.log) · [稳定版复现](../projects/W40/P085/reproduction.md) | 本地存储重开、筛选及空检索通过，上游类型测试 2 项通过 | 已解决 |
| 18:35:59 | 早期 Chroma 日志的通用提交字段指向初始快照 | 已确认案例使用稳定版 wheel 和源码，但记录器读取默认 checkout 路径 | 记录器读取当前锁定路径，重跑环境检查、案例、上游测试与课程断言 | [记录器](../tools/run-check.sh) · [复跑提交](../runs/W40/P085/20261229T103600Z-official.Rqo6Si/commit.txt) | 四次复跑均退出 0，日志提交与稳定标签一致 | 已解决 |

## 2026-12-30

| 时间 | 问题/现象 | 原因/判断 | 解决方法 | 技术手段/涉及文件 | 验证结果 | 状态/后续 |
| --- | --- | --- | --- | --- | --- | --- |
| 09:36:16 | RTX 5080 被识别，CUDA 探针失败 | 已确认运行内核缺少 NVIDIA 模块。遗留 580.119.02 用户态来自 NVIDIA 安装器，当前会话禁止 sudo 提权 | 用宿主建议的开源驱动替代组合做只读依赖模拟 | [驱动排查](../reports/nvidia-driver-20261230.md) | 固定内核预编译包依赖冲突。DKMS 组合模拟通过 | 待管理员执行和重新实测 |
| 09:38:40 | sherpa-onnx 的 8 kHz 样本严格词匹配失败 | 已确认重采样生效，识别只替换了一个专有名词 | 16 kHz 样本仍走全等断言。8 kHz 对照单独记录 WER 和差异 | [复现记录](../projects/W31/P054/reproduction.md) | 16 kHz WER 0%，8 kHz WER 9.09% | 已记录 |
| 09:43:00 | Pipecat 测试工具未返回自动注入的 EndFrame | 已确认 run_test 默认过滤自动结束帧 | 使用显式注入并按返回顺序断言 | [边界脚本](../projects/W35/P062/frame_contract.py) | 文本顺序和 EndFrame 均符合预期 | 已解决 |
| 09:50:06 | Kokoro 可选 STFT 上游波形重建两项失败 | 已确认实现缺少单侧频谱镜像系数、窗能量归一和指定长度的裁剪 | 在隔离副本补齐计算并保存补丁 | [原始失败](../runs/W33/P059/20261230T015006Z-upstream-test.FDfuLb/stdout.log) · [隔离补丁](../projects/W33/P059/custom-stft-compat.patch) | 使用补丁后原文件的 4 个测试通过。默认 TTS 实测 24000 Hz 单声道 | 隔离复跑通过 |
| 09:53:14 | Moshi Mimi 原版示例把设备字符串送进模型配置 | 已确认例程与当前加载函数签名不同 | 课程调用适配为 device 关键字，并用本地合成语音 | [复现记录](../projects/W35/P061/reproduction.md) | 流式和批量输出均为 105600 个 24 kHz 样本 | 已解决 |
| 09:59:01 | Qdrant 二进制归档按字节拼接后 SHA-256 不符 | 已确认文件长度正确，完整校验失败 | 保留失败产物。切换至官方 OCI 镜像摘要并核验版本 | [失败日志](../runs/W40/P086/20261230T015901Z-env.g7KiXS/stderr.log) | 校验失败的归档未进入运行环境 | 待 OCI 环境复验 |
| 10:02:17 | Temporal 开发实例启动后客户端就绪探针超时 | 已确认短超时和 SQLite 初始化共同影响时序 | 调整为官方内存开发实例，使用当前 CLI 支持的 -o json | [工作流日志](../runs/W45/P092/20261230T021012Z-official.QqmI4w/stdout.log) | 正常 1 次、瞬时失败重试 2 次、明确拒绝失败，独立复跑通过 | 开发实例通过。持久数据库案例待扩展 |
| 10:09:10 | Guardrails 无上下文对象无法启动检查 | 已确认执行器要求上下文提供属性访问 | 为无外部依赖的关键词规则传入空上下文对象 | [运行脚本](../projects/W44/P091/keyword_case.py) | 两轮均允许清洁输入且阻断配置词 | 已解决 |
| 10:16:14 | Mobile MCP 枚举时无法创建本机 Unix socket | 已确认项目绝对路径超过 socket 允许长度 | 给设备 CLI 使用本次运行专用的短临时路径，并保存退出证据 | [修复入口](../projects/W43/P080/verify.sh) | 两次 MCP 设备枚举返回空数组，上游 3 项通过 | 设备发现通过，应用动作等待模拟器 |
| 10:26:56 | Qdrant REST 查询首轮读超时，上游脚本空请求头参数报错 | 已确认建集合单次耗时 23.53 秒，上游空头部数组展开异常 | 使用官方镜像同版二进制，限制分段及线程并提高时限；上游脚本使用普通课程头部 | [Qdrant 复现](../projects/W40/P086/reproduction.md) | 排序 [1,2]、筛选 [2]、错误向量维度 HTTP 400，上游脚本通过 | 已解决 |
| 10:32:05 | Fish Speech 依赖编译找不到 portaudio.h | 已确认基础工作站仅有运行库，独立构建需要开发头文件 | 将 Ubuntu 包解到项目缓存，给独立构建显式指定头和链接路径 | [Fish Speech 复现](../projects/W34/P060/reproduction.md) | 官方 codec 生成 190464 帧，独立解码逐样本一致，12 项上游通过 | 已解决 |
| 10:42:05 | Playwright MCP 已生成快照，但首次测试夹具未按时退出 | 已确认浏览器快照由工具写入文件，PID 命名空间里的临时 HTTP 进程仍存活 | 验证真实快照文件，按 PID 清理独立 HTTP 夹具并保留回环隔离 | [Playwright MCP 复现](../projects/W42/P077/reproduction.md) | 正向与 404 页面快照通过，2 项上游通过 | 已解决 |
| 10:44:20 | Graphiti 写入可用，测试误迭代整个 SearchResults，且退出时索引任务仍运行 | 已确认关系存于 edges，分组驱动启动索引任务 | 校验 edges，写入明确事实时间并等待后台索引结束 | [Graphiti 复现](../projects/W41/P082/reproduction.md) | 指定分组 1 条、未知分组 0 条，复跑标准错误为空 | 已解决 |
| 10:46:49 | 重查 GPU 探针依然退出 9 | 已确认会话仍为 NoNewPrivs=1，当前内核未加载 NVIDIA 驱动 | 用户确认先继续 CPU 和仿真，驱动恢复后再触发 GPU 实测 | [驱动复查](../reports/nvidia-driver-20261230.md) · [五项目入口](../reports/gpu-prerequisites.md) | 五个项目的复现记录均有当前驱动阻塞说明 | 待工作站驱动恢复 |
| 10:48:19 | Crawl4AI 的极简合成页面被内容检测器标记为无有效内容 | 已确认页面仅 18 个可见字符，运行库按小页面阈值拦截 | 给本轮同一个回环页面补上有用的标题和说明，保持现有检测逻辑 | [首次记录](../runs/W39/P071/20261230T024819Z-contract.GRny4y/stderr.log) · [复跑](../projects/W39/P071/reproduction.md) | JavaScript 记录 1 条，缺页 HTTP 404，11 项上游通过 | 已解决 |
| 10:53:46 | Cognee 离线代码图连接时缺 Ladybug JSON 扩展 | 已确认 Linux 轮包尝试从官方服务安装当前版本扩展 | 下载该版本平台二进制并放到隔离安装的上游预置目录 | [组件复现](../projects/W41/P083/reproduction.md) | 查询到两个指定函数，导出 Mermaid，24 项上游通过 | 已解决 |
| 10:56:27 | Coolify 数据迁移完成但 Reverb 端口未就绪 | 已确认初始化阶段缺安装器应创建的 SSH 密钥文件，应用未完成标准引导 | 独立容器卷生成无外部授权的夹具密钥，并同时等待 HTTP 与 Reverb | [本机服务日志](../runs/W46/P094/20261230T025817Z-official.Yr7jA3/metrics.json) | 实际迁移 535 项，HTTP 200，二次实例受保护接口返回 401 | 本地应用入口通过 |
| 14:19:30 | 增量整树检出反复超时 | 已确认上游 Git 引用与提交可取，自动批量索取大批 blob 时断流，超时一度留下子进程 | 将 Git 进程组纳入超时回收，固定发行引用后分批取得学习路径所需的 Git 对象 | [下载器](../EmbodiedAI_OSS_Expansion_64/scripts/source_checkout.py) · [下载清单](../EmbodiedAI_OSS_Expansion_64/inventory/download_log.json) | 55 个固定提交可核验，初次 7 个完整浅检出、48 个稀疏检出 | 大型仓库按案例扩展源码 |
| 14:32:46 | 原会话的 NVIDIA 状态需要刷新 | 已确认新活动内核识别 RTX 5080，并绑定 595.112.13 驱动 | 用 PyTorch 在 CUDA 上运行矩阵乘法，随后按各项目依赖复跑 | [驱动复查](../reports/nvidia-driver-20261230.md) | 64×64 矩阵乘法误差 0，设备能力为 12.0 | GPU 项目逐项核对 |
| 14:37:33 | 两个增量项目的文件解析失败 | 已确认 P125 样例采用 Python 2 异常语法，P150 文件带有 Colab/IPython 的 `!pip` 单元语法 | 保留完整文件与报错位置，按项目实际运行环境单列后续验收 | [P125](../EmbodiedAI_OSS_Expansion_64/analysis/P125/SOURCE_INDEX.md) · [P150](../EmbodiedAI_OSS_Expansion_64/analysis/P150/SOURCE_INDEX.md) | 55 个静态检查中 53 个退出 0 | 待匹配解释器和入口复验 |
| 14:44:22 | nvblox 的首次 CUDA 配置被旧 CMake 声明和 SQLite 下载打断 | 已确认 CMake 4.5 对 gflags 的旧声明报错，SQLite 公开下载发生 TLS 断流 | 在独立构建区启用最低兼容策略，按上游固定摘要校验 SQLite 源文件 | [P048 复现](../projects/W12/P048/reproduction.md) | 真实 CUDA 平面/球场景 10 项，Mapper 11 项，无效深度 5 项通过 | 当前案例通过 |
| 14:45:38 | Mobile MCP 需要从空列表推进到应用交互 | 已确认原工作环境无测试设备，Android 工具和镜像分段下载完成 | 使用本机 KVM、隔离网络与无头 API 34，编译课程计数器并执行 MCP 交互 | [P080 复现](../projects/W43/P080/reproduction.md) | 两个独立模拟器的计数均由 0 变为 1，无效点击均被拒绝 | 模拟器用例通过 |
| 14:47:35 | SAM 3 恢复驱动后仍无法运行官方权重 | 已确认 CUDA 张量通过，匿名访问官方权重返回 HTTP 401 | 保留同版本权重访问探针及 GPU 运行证据 | [P034 复现](../projects/W06/P034/reproduction.md) | 128 元素 CUDA 求和为 256，权重访问退出 1 | 待获得官方权重授权 |
| 14:50:27 | RSL-RL 全套测试的 ONNX 导出失败 | 已确认旧 ONNXScript 缺接口，升级后继承的旧 W&B 描述符与新 Protobuf 冲突 | 独立覆盖层锁定导出依赖，并为课程进程启用 Protobuf 的 Python 实现 | [P131 环境](../EmbodiedAI_OSS_Expansion_64/analysis/P131/ENV.md) | 复跑 297 项通过、12 项跳过，PPO 同种子最大参数差为 0 | 当前案例通过 |
| 14:58:48 | Isaac Lab 默认源码与本机运行时主版本不同 | 已确认默认源码面向 Isaac Sim 6.3，工作站已有可运行的 Isaac Sim 4.5 | 为同一上游的兼容发行版建立固定检出和独立环境，短训后冷启动回放两次 | [P017 复现](../projects/W14/P017/reproduction.md) | 官方两环境 Cartpole 训练 32 步，上游 6 项通过，回放的五项轨迹最大差为 0 | v2.3.1 通过，默认 3.1 待配套运行时 |
| 15:05:29 | FoundationPose 原 CUDA 插件需匹配 Blackwell | 已确认本机 PyTorch 为 cu128，旧容器和缺头文件的本地构建不能覆盖当前显卡 | 按 CUDA 12.8.1 构建独立扩展，核验作者权重及 RGB-D 样例 | [P042 复现](../projects/W09/P042/reproduction.md) | 官方两帧完成注册和跟踪，首帧 252 个位姿候选实际评分 | 当前 CUDA 案例通过 |
| 15:10:50 | FoundationStereo 检查点包含默认权重模式未放行的配置元数据 | 已确认受限反序列化拒绝 NumPy 标量和 OmegaConf 配置元数据 | 核验作者检查点 SHA-256，保持 weights_only 并显式允许本例需要的基础数据类型 | [P039 复现](../projects/W09/P039/reproduction.md) | 官方双目产生 117,465 点，独立复跑有效深度最大绝对差为 0 | 当前 CUDA 案例通过 |
| 15:18:00 | SAPIEN 的窗口与 Vulkan 渲染后端需要图形设备 | 已确认 MuJoCo 和 SAPIEN 的场景加载分别有可用的离屏后端 | 为 SAPIEN 显式选择本机 Mesa 软件驱动，使用固定发行版的上游示例 | [P106 实验](../EmbodiedAI_OSS_Expansion_64/analysis/P106/EXPERIMENT.md) | 物理步进和离屏 RGB-D 通过 | 当前离屏案例通过 |
| 15:26:00 | ManiSkill 原规划入口在本机触发段错误 | 已确认问题出现于 NumPy 2 与当前 MPLib 二进制组合 | 为固定发行版的独立环境锁定 NumPy 1.26.4，重跑原 PickCube 规划 | [P107 实验](../EmbodiedAI_OSS_Expansion_64/analysis/P107/EXPERIMENT.md) | 74 步后判定抓取摆放成功，目标误差约 7.166 mm，上游 19 项通过 | 当前案例通过 |
| 15:28:00 | OpenSCAD MCP 的本地回环测试首轮被代理配置干扰 | 已确认回环 HTTP 请求继承了宿主的代理环境 | 在隔离测试进程清理代理变量，用上游工具生成与检查同一实体 | [P149 实验](../EmbodiedAI_OSS_Expansion_64/analysis/P149/EXPERIMENT.md) | 12 三角面、24 mm³，四张视图生成，上游 61 项通过 | 当前案例通过 |
| 15:34:00 | 四个旧版步态项目导入 Isaac Gym 失败 | 已确认三套本机解释器未装独立 Isaac Gym，项目要求旧版专用运行时 | 记录源码所需版本、供应商许可入口和本机探针结果 | [RoboJuDo](../EmbodiedAI_OSS_Expansion_64/analysis/P113/ENV.md) · [RL-MPC](../EmbodiedAI_OSS_Expansion_64/analysis/P117/ENV.md) · [Parkour](../EmbodiedAI_OSS_Expansion_64/analysis/P119/ENV.md) · [Walk These Ways](../EmbodiedAI_OSS_Expansion_64/analysis/P148/ENV.md) | 四项目运行探针退出 1 | 等待获准的兼容运行时 |
| 15:34:07 | ROSA 需要验证工具链路，且上游示例依赖模型服务 | 已确认原版工具可查询隔离 Humble 图，原执行器可接入确定性本地模型 | 独立 ROS 域发布温度夹具，执行器只注册选定读工具 | [P133 实验](../EmbodiedAI_OSS_Expansion_64/analysis/P133/EXPERIMENT.md) | 读得 21.75 °C、方差 0.04，未注册写工具被拒绝，上游 95 项通过 | 本地隔离选例通过 |
