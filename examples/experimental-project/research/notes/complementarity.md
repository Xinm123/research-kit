# 互补性、状态与失败机制

**虚构分析**。原始教学数字只有一个位置：[fictional-observations.json](fictional-observations.json)。它不是 Run，不伪造执行时间、机器、Git commit 或数据集 revision。

T01 的教学失败条件是相关片段彼此重复，同时缺失早期必要约束。T02 的额外状态抽取消耗未匹配，所以 6/10 与 8/10 不能证明公平优势，也不能外推；2 个已检索仍失败情节说明 presence 不等于 utilization。绝对增量和小样本比率仅为教学观察，不是统计推断。

竞争解释包括更多预算、人工 coverage 标签泄漏、片段长度差异以及任务选择偏差。M02 需固定总 token/调用预算，单独加入“额外调用但无状态选择”对照，并检查标签是否只依赖当时可见信息。未来正式实验必须导出 resolved config、版本与真实 Run；本 Note 不事后猜补 provenance。

反面结果的含义：如果预算匹配后收益消失，撤回效率解释；如果 stale constraint 引发失败，不能通过删掉失败任务维持好结果。T01 暂停而非删除，旧失败条件在新 Agent 接管后仍有价值。
