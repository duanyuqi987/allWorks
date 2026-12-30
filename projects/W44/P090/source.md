# P090 Gitleaks 源码学习记录

锁定提交 5f6ec56cfa6f8c67648d863582c7ae2f206d5c1c。Go 1.24.11 安装包校验了官方发布摘要。本课只扫描运行目录里的合成标记仓库。

1. CLI main.go 启动 Cobra 子命令。git 扫描从 Git 数据源取得提交差异，随后把文本片段交给 Detector。[CLI](https://github.com/gitleaks/gitleaks/blob/5f6ec56cfa6f8c67648d863582c7ae2f206d5c1c/main.go#L11) · [Git 扫描入口](https://github.com/gitleaks/gitleaks/blob/5f6ec56cfa6f8c67648d863582c7ae2f206d5c1c/detect/git.go#L19)
2. DetectSource 在检测对象上迭代源片段，detectRule 组合预匹配、正则、边界和规则配置后生成 Finding。课程规则只允许识别独有的合成前缀。[检测源](https://github.com/gitleaks/gitleaks/blob/5f6ec56cfa6f8c67648d863582c7ae2f206d5c1c/detect/detect.go#L208) · [规则实现](https://github.com/gitleaks/gitleaks/blob/5f6ec56cfa6f8c67648d863582c7ae2f206d5c1c/detect/detect.go#L371)
3. 官方 README 给出 git、dir 和 --redact 入口。测试在样本 Git 中检查真实报告恰有 1 条并做全量脱敏，在单独空夹具目录中得到 0 条。[官方入口](https://github.com/gitleaks/gitleaks/blob/5f6ec56cfa6f8c67648d863582c7ae2f206d5c1c/README.md#commands)
