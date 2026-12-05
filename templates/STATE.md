# Mission & rolling recovery state

参考结构；仅在存在恢复需求时实例化到项目 `.agent/STATE.md`，替换指导语，不创建空状态系统。

Current Mission：真实 MS-ID、Planned/Active/Paused/Completed/Stopped，目标与关联科学上下文。
Contract：目标、范围、科学/操作/资源权限及来源；预算上限、成功/停止条件。可引用复杂独立 Contract，不能自签授权。
Last verified：带时区的实际核查时间。Current focus：目前待回答的科学问题。
Execution：关键已完成工作、活跃 Job/位置/Owner、未分析结果与必要 Run/Checkpoint 引用。State 是最近已知，不是实时监控。
Recovery：代码/worktree 与未提交修改保存位置，实际环境与必要数据/产物引用；未知事项明确写 Unknown。
Budget：各资源 Authorized / Consumed / Committed / Available，未知不当零，不随 Session/机器/模式重置。
Constraints：待决事项及局部影响；独立且已授权可继续的工作。
Next action：先核实真实 Job、预算、代码和产物，再重评下一步；不盲目执行旧计划。

滚动替换当前状态。Mission 结束后将重要授权、预算事实、证据和成果保留在适当持久载体，不随 State 清理丢失。
