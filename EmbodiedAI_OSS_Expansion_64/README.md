# 具身智能开源项目增量课程

增量承接原有 W01–W48，保留四组共 64 条原始记录。实际新增 Git 仓库从 P096 编号。短链、公开仓库数字标识与旧课程复用关系集中保存在 `inventory/`。

- [运行环境](reports/00_env.md) · [原始记录](inventory/incoming.tsv) · [新增项目索引](inventory/project_index.csv)
- [身份核验与去重数据](inventory/resolved_manifest.json) · [待核验条目](inventory/pending.tsv)
- [64 周路线](docs/64周学习路线.md) · [逐仓验收](reports/FINAL.md) · [64 条记录对照](inventory/cross_reference.md)
- [回到原 48 周](../readme_20261229.md)

先完成本机 CPU 和仿真可运行的案例。每个项目的 `analysis/Pxxx/` 包含环境、源码、许可和实验说明。`labs/Pxxx/` 放可复跑代码与测试。运行脚本把真实执行结果保存到本机 `runs/`。

~~~bash
cd EmbodiedAI_OSS_Expansion_64
/usr/bin/python3 scripts/repo_pipeline.py download --allow-large --ids P096 P098 P102 P103
/usr/bin/python3 scripts/report.py
~~~

下载清单同时记录固定 Git 提交、实际检出文件数和 Git 树的总路径数。体积较大的仓库先检出学习入口与案例相关源码，实际工作树路径见各项目的 `source_scope.txt`。需要整仓的项目可以从同一远端展开固定提交，附件、上游工作树、模型和原始日志位于本地。
