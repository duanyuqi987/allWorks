# P073 Docling HTML 转 Markdown

使用上游 README 的 DocumentConverter.convert 和 export_to_markdown，格式约束为 HTML。输入是本地生成的工位清单，复跑目录包含原 HTML、摘要和 Markdown。 [官方入口](https://github.com/docling-project/docling/blob/1576517131461757620d1acec062f25e3cf16d82/README.md)

~~~bash
cd /media/ps/lanyuebot/ThirdWorks/allWorks
bash projects/W39/P073/verify.sh
bash projects/W39/P073/verify.sh upstream-test
bash projects/W39/P073/verify.sh contract
~~~

标题与两条物料明细均被保留，表格为 3 行 2 列。未知格式返回 skipped。选定的上游 HTML 测试 6 项通过。PDF 布局和 OCR 路径需依格式加载对应模型。 [转换生成的 Markdown](../../../runs/W39/P073/20261230T014742Z-official.xfWTt2/inventory.md)

## 本次验收证据

| 阶段 | 命令 | 输出 | 退出码 |
| --- | --- | --- | --- |
| 环境 | [命令](../../../runs/W39/P073/20261230T014408Z-env.MVHxff/argv.sh) | [输出](../../../runs/W39/P073/20261230T014408Z-env.MVHxff/python.txt) | [退出码](../../../runs/W39/P073/20261230T014408Z-env.MVHxff/exit-code.txt) |
| 官方案例 | [命令](../../../runs/W39/P073/20261230T014742Z-official.xfWTt2/argv.sh) | [输出](../../../runs/W39/P073/20261230T014742Z-official.xfWTt2/metrics.json) | [退出码](../../../runs/W39/P073/20261230T014742Z-official.xfWTt2/exit-code.txt) |
| 上游测试 | [命令](../../../runs/W39/P073/20261230T014744Z-upstream-test.IDfkUg/argv.sh) | [输出](../../../runs/W39/P073/20261230T014744Z-upstream-test.IDfkUg/stdout.log) | [退出码](../../../runs/W39/P073/20261230T014744Z-upstream-test.IDfkUg/exit-code.txt) |
| 课程断言 | [命令](../../../runs/W39/P073/20261230T014748Z-contract.Lp5XZp/argv.sh) | [输出](../../../runs/W39/P073/20261230T014748Z-contract.Lp5XZp/metrics.json) | [退出码](../../../runs/W39/P073/20261230T014748Z-contract.Lp5XZp/exit-code.txt) |
