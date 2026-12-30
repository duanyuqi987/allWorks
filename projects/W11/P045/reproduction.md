# P045 ORB-SLAM3 在 TUM RGB-D 的 CPU 复现

远程 Ubuntu 22.04.5 上，以 C++17、OpenCV 4.5.4、Eigen 3.4.0 和宿主已安装的 Pangolin 构建。第三方库和可执行文件由课程独立的源码副本生成。原始 C++17 构建在三处 bool 自增失败，本地兼容层按旧 C++ 行为显式置真。RGB-D 示例关闭 Pangolin 与 OpenCV GUI，其跟踪、建图和轨迹导出路径仍由官方程序执行。 [初次构建](../../../runs/W11/P045/20261230T013606Z-build.eIEzDM/stderr.log) · [编译兼容差异](../../../runs/W11/P045/20261230T013900Z-build.uxQs1w/compiler-compat.diff) · [无界面改动](../../../runs/W11/P045/20261230T014144Z-build.V9GC5E/disable-viewer.diff)

TUM fr1/xyz 是发布方推荐的入门录制，实拍 RGB、深度与独立位姿参考都来自官方归档。课程按 HTTP ETag 固定对象并校验了 448,204,271 字节和归档成员，将本地 SHA-256 写入日志。原始归档保存在本机。关联允许 20 ms 的时间差，绝对误差采用无缩放的刚体对齐，相对误差采用约 1 秒间隔。 [官方数据页与论文引用](https://cvg.cit.tum.de/data/datasets/rgbd-dataset/download) · [输入摘要](../../../runs/W11/P045/20261230T014841Z-official.5WWmPH/inputs.sha256)

~~~bash
cd /media/ps/lanyuebot/ThirdWorks/allWorks
bash tools/run-check.sh W11 P045 build 1350 -- bash "$PWD/projects/W11/P045/build.sh" compat
bash tools/run-check.sh W11 P045 build 180 -- bash "$PWD/projects/W11/P045/build_headless.sh"
bash projects/W11/P045/verify.sh upstream-test
bash projects/W11/P045/verify.sh official
bash projects/W11/P045/verify.sh contract
~~~

| 实际运行 | 配对帧 | 输出帧 | 位姿参考匹配 | ATE RMSE | 1 秒平移 RPE RMSE | 跟踪耗时中位数 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 官方 RGB-D 示例离屏复现 | 792 | 792 | 790 | 0.01055 m | 0.01734 m | 10.30 ms |
| 独立对照复跑 | 792 | 792 | 790 | 0.01032 m | 0.01678 m | 10.57 ms |

原版 rgbd_tum 少参数入口按预期返回 1。自动化断言了配对时间、轨迹非空、覆盖率、位姿数值有限以及已知刚体配准。两次运行都覆盖输入的全部 792 帧，跟踪和局部建图线程并发执行，两次误差略有差异。本轮测得的是 TUM RGB-D 短序列的 CPU 结果。W11 的 EuRoC 或 TUM-VI 惯性模式和闭环效果仍待独立测量。 [官方运行指标](../../../runs/W11/P045/20261230T014841Z-official.5WWmPH/metrics.json) · [独立回归指标](../../../runs/W11/P045/20261230T014923Z-contract.b7xxeP/metrics.json) · [上游入口对照](../../../runs/W11/P045/20261230T014149Z-upstream-test.1AWYA0/stdout.log)
