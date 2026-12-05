# MS-001 — Mission & recovery（模拟，非实际授权）

Last known checkpoint: 2026-12-04T13:00:00+08:00（教学构造时间，不是观测）。Lifecycle: Active。
Objective：澄清 M02 的状态互补性机制与预算混杂。Scope：现有短任务 Anchor；Flexible Mainline。
模拟 Contract：允许分析教学证据、设计控制、局部修改；不允许真实模型调用、GPU、付费 API、对外发布或扩展正式评价。
Success：可说明区分机制的设计和剩余证据缺口；Stop：边界改变、预算未知/不足、Human stop 或无更多信息价值。

Current focus：完成负面机制分类；共享科学背景在 [RESEARCH.md](../RESEARCH.md) 和其主题链接。
Execution：无实际科研 Run、远程 Job 或 Checkpoint。本地 toy 是独立工具测试；不能当成科研进展。
模拟预算（非实测）：Authorized=60 CPU-min；Consumed=12；Committed=8；Available=40。跨 Session 不重置。真实资源消耗为 Unknown，不能用这些数字批准真实计算。
Owner：此教学情境单主要执行者，文字不构成锁。
Constraints：长时程评价等待 Human；现有负面分析可独立继续。真实实际权限以当前用户任务为准，此文件不授予任何权限。
Recovery：无真实训练可恢复；需要复现实验时先补代码/数据/模型/环境版本。若出现旧 Running 引用，先核查真实 Job，无法访问则 Unknown，不重跑。
Next：读当前科学理解，核查实际文件和有效授权，再重评机制分类；不是自动执行旧任务列表。
