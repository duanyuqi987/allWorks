# P085 Chroma 本地持久化与检索复现

Chroma 1.5.9 和 Python 3.12.13 匹配上游固定发行版。使用 README 里的集合写入和查询接口，给三条记录提供二维合成向量，随后从同一存储路径重新打开集合。全部操作发生在隔离网络命名空间内。

~~~bash
cd /media/ps/lanyuebot/ThirdWorks/allWorks
bash tools/run-check.sh W40 P085 official 100 -- \
  unshare --user --map-root-user --net --kill-child \
  env ANONYMIZED_TELEMETRY=False \
  "$PWD/envs/P085/1.5.9/bin/python" "$PWD/projects/W40/P085/local_query.py"
~~~

最近邻顺序为 camera、fixture；筛选 kind=speech 时只得到 speech；没有匹配的过滤条件返回嵌套空列表。该空结果在 W48 回归检查中映射为缺观察输入。此实验验证检索合同，语义模型质量仍需独立数据。

[官方接口说明](https://github.com/chroma-core/chroma/blob/11f3c7435e71024aa0a2b53710a28d3289d922d1/README.md) · [持久化和检索指标](../../../runs/W40/P085/20261229T103600Z-official.Rqo6Si/metrics.json) · [上游类型测试](../../../runs/W40/P085/20261229T103602Z-upstream-test.tu377i/stdout.log)
