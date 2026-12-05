# Specification 08 — Handoff & Resume

> 已确认设计整合。Resume Research 不退化为 Resume Tasks。

[整体设计](../DESIGN.md) · [来源 S08](../SOURCES.md#s08) · [连续性验收场景](11-integration-and-validation.md#s11-3)

<a id="s08-1"></a>
## 08.1 Research Continuity & Handoff Architecture

采用 **Handoff-ready by Design + Persistent Workspace + Minimal Recovery Context**。交接能力来自日常科研积累，不依赖离开前专写完整报告、原始聊天或 Agent 内部 Memory。

| 连续性维度 | 应能理解或恢复 |
|---|---|
| Scientific | 当前问题、Mainline、假设、发现、不确定性及研究理由 |
| Decision | 重要选择、当时依据和当前有效授权 |
| Execution | 当前目标、已有进展、活跃/未完成工作及下一步线索 |
| Computational | Run、实际 Job、结果、Checkpoint、消耗及在途资源 |
| Environment | 实际代码、依赖、数据、模型与任务兼容运行条件 |

支持 Task、Run、Mission、Track、Project 不同交接范围，读取与核查成本随当前目标调整，不强制每次全项目审计。普通项目无活跃 Mission 也能从知识恢复研究。

默认 Persistent Workspace + Rolling State；`HANDOFF.md`、Session Report、专门交接管理系统均不默认创建。Native Resume 是可用增强，Workspace Resume 是不依赖旧 Session 的基础验收目标。意外中断时从已保存资产恢复，允许未保存临时推理损失，不宣称零损失。

<a id="s08-2"></a>
## 08.2 STATE.md & Minimal Recovery Context

`.agent/STATE.md` 是 **Thin Execution State + Rolling Checkpoint + Reference-based Recovery**：回答 Where to resume。`AGENTS.md` 是稳定 How to work，`RESEARCH.md` 是丰富 What we know，三者不混用。

| 逻辑模块 | 必要内容 |
|---|---|
| Current Mission | 当前任务或 Mission、生命周期与有效授权 |
| Current Focus | 当前具体科学问题和执行焦点 |
| Execution State | 关键已完成工作、活跃 Job、未处理结果与未完成事项 |
| Recovery Context | 必要代码/Worktree、环境、位置、Job 和产物引用 |
| Constraints & Blockers | 预算、在途承诺、限制、待决事项与阻塞 |
| Next Action | 恢复后优先核查和继续工作的建议 |

基本信息包括任务/焦点、下一步和最后更新时间。正式 Mission 保存身份、生命周期与授权；活跃实验、代码修改、机器环境、Checkpoint、Owner 或 Human 待决事项，仅在影响恢复时保存。信息能由 Run、Git、Notes、Roadmap 获取时引用，不复制。

默认单 Agent/单活跃 Mission 将 Contract 与 State 合并一份文件，但逻辑分离。授权复杂或需独立维护时可分 `.agent/MISSION.md` 与 State；多 Mission 可用 `.agent/missions/MS-001.md` 等分别保存，根 State 仅做活跃导航与项目级约束。所有路径是按需选择，不要求预建。

没有持续执行或恢复价值时可不创建 State。简单任务约 10–20 行、普通 Mission 约 20–60 行是软参考，复杂任务依靠引用；真正标准是恢复准确和阅读成本，不是硬行数。

重大执行变化及时更新同一份当前状态，尤其高成本远程 Job 不应等 Session 结束才记录。普通代码修改或普通 Run 完成仅在影响恢复时更新。State 不记录完整科学背景、方法、全部结果、长期历史、全量配置、对话或凭证。

State 保存 **Last Known State**。恢复时核查 Run/Scheduler、Git/实际代码、资源、产物与最新有效授权。`Running` 可能已结束，无法核实则明确 Unknown；Next Action 是旧 Checkpoint 的建议，需要重评。

必要恢复状态与 Contract 应持久保存，可纳入 Git 或其他可靠同步；临时 Scratch、缓存、Session 日志、凭证与本地敏感配置不纳入共享知识。不要求每次更新 State 都 Commit，但重要交接和迁移前确保必要资产实际已同步。Git 中有 State 不代表 Job、未提交修改和外部产物也已同步。

Mission 结束后将重要成果整合到知识/证据/历史，压缩或清理当前执行信息；无恢复需要可移除 State。历史授权、累计预算、科学结果与终止原因仍留在适当持久记录，不能随 State 清空丢失。默认不增加 `TODO.md`、`PLAN.md`、`CHECKPOINT.md`、`PROGRESS.md` 或无限 Session Log。

<a id="s08-3"></a>
## 08.3 Cross-session & Cross-agent Resume

采用 **Session-independent Research + Progressive Recovery + Verified Continuation**。理想使用入口是“继续这个科研项目”或“恢复活跃 Mission”，前提是 Workspace 可访问且必要信息已保存；多 Mission 目标无法推断时才确认缺失范围。

恢复的五个逻辑动作是 Orient、Recover Research Context、Recover Execution Context、Verify Current Reality、Reassess & Continue。统一总结为 **Read → Verify → Reconcile → Reassess → Continue**；两种表达描述同一恢复过程，不是两套协议，也不强制固定工具顺序或 Resume Report。

先读必要约定、当前问题和焦点；再按当前任务读 Contract、Track、Milestone、Note、证据和历史；核实实际事实和新变化，协调冲突，重新判断下一步。目标是获得足够科研理解，不是重建旧 Context Window 或读完所有文件。

核查当前 Human 指令、有效授权、Mainline/Roadmap、实际 Job、代码修改、结果、产物与累计资源。授权冲突不能自行解决时只暂停受影响操作。不能给所有文件设置一条无条件优先级；按职责确定事实与授权来源。

新 Agent **Inherit Evidence, Reassess Judgments, Respect Authorization**。可指出旧方法缺陷、漏读文献或不公平比较，但不每次从头否定整个项目。旧计划仍合理则继续，新证据、Human 优先级、重复执行或预算耗尽则调整。

未完成分析从 Note 恢复；未提交代码检查实际差异；已提交 Job 先核查；已完成未分析结果直接分析；中断训练核实有效 Checkpoint；待决事项保留等待。没有正常交接时利用已保存知识、State、Run、文件和运行事实重建必要上下文，明确缺失与科学影响。

<a id="s08-4"></a>
## 08.4 Cross-machine & Cross-environment Migration

采用 **Portable Workspace + Reconstructable Environment + Selective Asset Migration**。Agent Location、Workspace Location 和 Compute Location 可以分开。更换 Agent 或机器不要求移动正在运行的实验。

支持远程执行、必要资产迁移及按实际需求分布式工作；默认 Git、普通文件同步与现有基础设施，不自建同步/迁移平台。迁移重点是恢复当前科研活动，不要求克隆整个机器或在所有环境中完全一致。

| 资产 | 恢复策略 |
|---|---|
| 科研知识、规划、Contract、必要 State | Git 或可靠文件同步，核查最新有效内容 |
| 代码与配置 | Git + 可恢复的实际未提交修改、Worktree/补丁 |
| Run Records、小型图表 | 持久同步，保留来源关系 |
| 大型数据与模型 | 可定位版本重新获取或访问共享存储 |
| Computational Checkpoints | 按任务需要选择性迁移并检查可用性 |
| 外部参考仓库 | 实际 Commit/Fork/Patch 或必要快照，见 `external/` 规范 |
| 环境 | 保存可定位定义与版本，目标机按需重建并验证任务兼容性 |
| 本地设备/路径配置 | 与科学配置分开，在目标环境配置 |
| Credentials | 在目标环境配置必要访问；不随科研文档存放明文 |
| 原生 Session 与可重新获取缓存 | 默认不要求迁移 |

Clone 成功不代表恢复完成；检查所需数据、模型、结果、环境与权限是否实际可用。无法恢复的修改或产物应披露，不虚称完整复现。

远程 Job 可留在原 Compute；新 Agent 有权限时优先接管监控和分析，无权限则状态 Unknown。不能因为本机无进程就断言远程已停止，也不能自动重跑同一昂贵实验。

跨 Harness 保持科学语义与开放记录，工具加载、Session、权限和持续执行能力需重新核实并薄适配。Research Portability 不等于 Runtime Equivalence；任务兼容不代表结果在科学上已经等效，必要复现按评价问题验证。

Kit 不可用时，基础科学理解、讨论、Mission 恢复和可访问结果分析仍可继续；若正式实验依赖 Kit 工具，应恢复其实际版本或说明替代/复现限制。

<a id="s08-5"></a>
## 08.5 Execution Ownership & Handoff Validation

采用 **Clear Execution Ownership + Conflict-aware Cooperation + Practical Handoff Validation**。执行责任与共享科学知识的所有权分离。默认单 Mission、单主要执行者；单 Agent 通常无需额外 Owner 字段，多 Agent 或自动接管时才显式协调。

正常交接明确释放、核查并接管执行责任；意外失联不能假定原 Agent 已停。先核查 Owner、Job、代码修改和预算承诺，避免重复启动、覆盖和资源超限。多个 Agent 可分析共享证据；冲突写入和执行需真实协调机制。

Unintended Duplication 与 Intentional Replication 分开。已有相同结果优先复用；正在运行优先接管/等结果；不同种子、独立复现和有明确科学目的的重复，建立新 Run 并保留目的。去重不能禁止科学验证。

| Recovery Outcome | 当前目标的恢复结果 |
|---|---|
| Ready | 必要知识、授权、资源与环境可用，能合理继续 |
| Partially Ready | 部分活动受限，仍有独立、有价值且已授权的研究可继续 |
| Blocked | 当前关键活动缺少必要信息、授权或资源 |

这些结果不是 Mission Lifecycle，也不新建持久状态系统。训练 Checkpoint 丢失可使训练受阻，但文献、分析或写作仍可继续。

验收以实际科研恢复为标准：能否准确说明当前问题与证据、理解重要决定、核实执行和资源、确定有科学价值的下一步、减少 Human 重讲背景和无意重复。可观察时间、Token、读取量、干预成本、证据完整性及研究质量，不提前统一硬阈值。

## 尚未验证的边界

本次没有进行真实中断、跨机器/环境迁移、远程 Job 接管或并发测试。自动接管、互斥、持续预算控制与实际可恢复范围受资产保存、环境访问和 Runtime 能力限制；设计文档不保证这些机制已存在。
