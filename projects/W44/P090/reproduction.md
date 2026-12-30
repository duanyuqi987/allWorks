# P090 Gitleaks 本地检测复现

使用官方 Go 1.24.11 的校验通过的发行包构建锁定源码。复跑创建课程自己的小型 Git 仓库，只提交合成标记；通过官方 git 入口检测后核对规则 ID、全量脱敏和预期非零退出。独立 dir 对照返回零条发现。

~~~bash
cd /media/ps/lanyuebot/ThirdWorks/allWorks
bash projects/W44/P090/verify.sh
~~~

真实扫描命中一条合成标记，脱敏报告保留规则而没有保留完整原始标记。上游执行 Detect 和 DetectRuleAllowlist 两组测试。

[正样本日志](../../../runs/W44/P090/20261229T102753Z-official.7jJYJa/stdout.log) · [空对照结果](../../../runs/W44/P090/20261229T102753Z-contract.vwXUIs/stdout.log) · [上游测试](../../../runs/W44/P090/20261229T102817Z-upstream-test.ILejId/stdout.log)
