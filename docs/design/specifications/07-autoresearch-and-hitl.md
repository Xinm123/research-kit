# Specification 07 — Autoresearch Protocol & Human-in-the-loop

> 已确认设计整合。Mission 与知识持久化支持自主科研；实际持续运行和控制由 Runtime 提供。

[整体设计](../DESIGN.md) · [来源 S07](../SOURCES.md#s07) · [Handoff & Resume](08-handoff-and-resume.md)

<a id="s07-1"></a>
## 07.1 Research Mission & Authorization

Mission 是目标导向自主科研的基本授权与执行单元，不是 Task、Milestone、Track 或 Session。它连接科学目标与行动，可跨五阶段、多个 Milestone 和 Track。普通 Idea 讨论、局部论文分析、代码修复或已有结果分析通常不需要显式 Mission；持续 Autoresearch 需要，复杂委托和交接按需采用。

Mission Contract 的逻辑内容是 Objective、Scope、Authority、Constraints、Resource Budget、Success Criteria、Stop Conditions、Related Context。可以引用已有约束、不必八个独立字段；须清楚研究什么、能自主到何程度、可用资源、何时停止。实际身份推荐 `MS-001`。

| 自主范围 | 定义 |
|---|---|
| Fixed Approach | 固定目标与核心方法，Agent 自主实现、实验和分析，不能自行替换核心路线 |
| Flexible Mainline（默认） | Anchor 稳定，假设、方法、验证和 Branch 可在授权内随证据演进 |
| Open Exploration | 在获准领域内探索问题和候选方法，允许尚无成熟 Mainline；不自动改变既有 Anchor 或扩预算 |

这三者是授权语义，可自然语言表达，不要求 Runtime 模式枚举。Interactive/Delegated/Autoresearch 则描述参与方式，不应与这三种科学自主范围混为一个状态字段。

授权包括 Scientific Scope、Decision Authority、Operational Authority、Resource Authority，来自项目长期授权或当前 Mission 的有效约定。Agent 可创建授权内子任务或 Mission，不能借创建文件自行扩权。未明确预算不能解释为无限资源；Roadmap、科学优先级、模式切换、Branch 或迁移均不是新授权。

重要 Mainline/科学规划调整在 Anchor 和授权内 Act and report；改变核心目标、重大正式评价变化、超范围资源/操作、不可逆操作、对外发布等，需相应确认或明确预授权。Human 的方向与资源决定不改变证据客观性。

Mission 应定义科学目标与边界，不预排所有实验。证伪、机制发现或条件性结论可构成成功；预算用完而问题未解决应如实停止，不强行宣称完成或消耗剩余资源。

<a id="s07-2"></a>
## 07.2 Autoresearch Loop & Adaptive Planning

采用 **Evidence-driven Research Loop + Adaptive Planning + Autonomous Scientific Judgment**。Agent 依当前问题、证据缺口与授权选择行动，分析新证据、更新认识和规划，再决定继续、变更或结束。

Exploration、Exploitation、Validation、Synthesis 是四类逻辑行动，不必软件模块化，也不要求固定比例。Agent 可以读文献、推导理论、改实现、实验、分析失效、生成图表或写作；自主科研不局限于自动搜索更高指标。

近期计划具体、远期灵活；新证据可推翻旧假设，允许重构验证路径、整合 Branch 或提前停止无价值实验。重评科学价值、信息增益、证据可信度、成本与风险，不机械执行固定列表。长期无进展时分析原因或调整策略，必要时结束或请求决策。

新认知进入已有知识和证据位置，重要变化驱动更新；不维护无限 Research Round 日志。Interactive 和 Autoresearch 使用同一套 Mainline、Notes、Roadmap、Run 和执行状态，无须导入另一模式知识。

<a id="s07-3"></a>
## 07.3 Resource Budget & Stop Conditions

采用 **Resource-bounded Autonomy + Value-aware Allocation + Explicit Stop Conditions**。预算是上限和约束，不是必须消耗的目标。资源可包含计算、API/资金、墙钟时间、存储及并发/执行规模，按项目实际需要表达。

项目、Mission、Action 的约束相互关联，局部活动不能突破总体限制。可区分 Hard Limit 与可选 Soft Budget；软性目标不覆盖硬边界。没有选择具体执行机制时，不能宣称限制已经强制落实。

| 预算量 | 含义 |
|---|---|
| Authorized | 当前有效授权的总资源 |
| Consumed | 已实际消耗 |
| Committed | 已启动/承诺任务的预计剩余消耗，避免与已消耗重复计算 |
| Available | 可用于新增活动的资源 |

基本关系是 `Available = Authorized - Consumed - Committed`，实际决策还考虑估计误差、安全余量、并行承诺和实际硬限制。不同资源单位分别核算，不把 GPU-hours、费用与时间直接相加。预算跨 Session、Agent、Harness 和机器累计，不能因切换或建立新 Mission 自动重置项目额度。

Agent 在授权内按科学价值分配资源，Mainline/Explore/Branch 无固定比例。新增实验前核查在途 Job 和预计消耗，不能只看静态记录的剩余额度。

停止或暂停条件包括：目标已满足、进一步价值不足、预算/其他约束触发、关键阻塞、Human 暂停或停止。局部阻塞不扩大到无关研究。继续运行的 Job 是否停止、完成当前步骤或保存 Checkpoint，要依实际指令、授权、安全停止能力和资源约束判断并核实；不能只改 State。

预算复用 Contract、Run Records、State 和实际资源记录，默认不建独立资源系统。高风险或无人值守需求下的硬限制需 Scheduler、进程/费用控制等实际机制验证。

<a id="s07-4"></a>
## 07.4 Human-in-the-loop & Dynamic Intervention

采用 **Dynamic Human Participation + Non-blocking HITL + Shared Research Continuity**。Human 可 Observe、Discuss、Suggest、Direct、Control；参与本身也是科研，不只审批。

Human 可在任意阶段深入讨论、调整重点、编辑文档、修改授权、暂停或重新引导。Agent 识别影响范围，更新相关科学理解、Roadmap、Contract/State 和必要 Job。目标与授权仍连续时保留 Mission ID；科学目标实质替换时才建立新身份或明确替代关系。模式切换本身不终止 Mission，也不自动停止全部后台实验。

决策请求应提供背景、科学理由、证据、选项、推荐、影响以及等待期间可继续做什么。Dashboard 的 Attention Required 显示摘要，复杂分析按需引用。不建立独立审批平台、Human Intervention Memory 或强制 `APPROVALS.md`。

等待期间仅阻塞依赖该授权/决定的活动，继续独立、有价值且已获准的分析、文献、候选方案设计或其他 Track。没有此类活动时合理暂停，不为维持活跃制造工作。推荐选项、预选项或等待时间不构成批准。

Human 可控制方向与投入，Agent 仍应基于证据指出主张不足、混杂、负面结果和替代解释。收到暂停/停止指令后，区分期望状态与实际状态，必要时执行真实控制并核查结果；文档写“Paused”不能证明 GPU Job 已停。

<a id="s07-5"></a>
## 07.5 Mission Lifecycle & Checkpoints

Mission Lifecycle 为以下五种语义状态，不与进程或恢复结果混用：

| 状态 | 含义 |
|---|---|
| Planned | 已形成目标与拟议执行安排，尚未活跃；不自动表示授权齐备 |
| Active | 在有效授权下推进，包括具体运行、分析或局部等待等情况 |
| Paused | 暂时停止自主推进，保留恢复条件与必要上下文 |
| Completed | 达到 Mission 成功条件，保存成果；不要求得到正面假设结果 |
| Stopped | 因预算、价值、Human 或其他终止条件结束；说明原因与未解决问题 |

执行状态可另描述当前运行、等待、阻塞或异常等情况；某个 Job completed、等待某个决定、恢复 Blocked 都不直接等于 Mission Lifecycle 改变。不引入一套强制复合状态机。

Mission 身份跨 Session、Agent、机器和参与模式稳定。暂停或切换不能重置预算和授权。完成时保存科学成果、关键依据、资源事实与必要授权历史，不要求独立完整 Mission Report。

三类 Checkpoint 分别是：Scientific（知识、发现与判断）、Execution（当前恢复上下文）、Computational（模型/计算断点）。它们进入各自权威载体，不为每次 Checkpoint 复制一套文档。

重要科学变化、启动高成本/远程实验、关键执行进展、Human 改授权、阻塞及交接等按影响与恢复风险触发保存。State 使用 Event-driven Rolling State，持续修订而非无限追加；不要求每轮研究或每次 Session 自动生成新文件。单活跃 Mission 默认一份轻量 State，复杂 Contract 或多 Mission 按需拆分。

<a id="s07-6"></a>
## 07.6 Autoresearch Runtime & Execution Architecture

采用 **Native-first Runtime + Persistent Workspace + Optional Thin Extensions**。科学层保存目标、知识、证据和状态；Agent 提供科学推理；Harness 提供 Session、工具、上下文与 Agent 执行；计算环境提供程序、GPU、进程和 Scheduler。不能让 Workspace 假扮 Runtime，也不能让 Runtime 成为科学知识唯一存储。

| 运行层次 | 适用方式 |
|---|---|
| Native Agent Execution（默认） | 直接用已有 Harness；原生恢复、Compaction、Human 交互和长程能力优先 |
| Lightweight Persistent Execution | 长程实验在实际支持的进程管理器/Scheduler 中独立于 Session 运行，后续接管 |
| Autonomous Session Continuation（可选） | 确需自动延续且 Harness 不足时，考虑薄 Launcher/Supervisor |

Persistent Experiment 不等于 Persistent Autoresearch。训练在后台运行不代表 Agent 仍在分析、规划与发起后续研究。Workspace 文件只能保存延续基础，不能保证 Human 离开后 Agent 持续运行。

若将来引入 Launcher，只负责检查 Mission 可继续性、启动 Session、处理退出与暂停/停止、避免重复启动、核实资源和有界异常恢复；不负责设计假设、选择 Mainline 或科学分析。不得无限重启 Agent。重启前核实 Human 控制、有效授权、Owner、活跃 Job、在途资源和上次异常；连续失败使用有限重试与停止机制。具体机制未实现。

同 Mission 默认一个主要执行者，不同 Mission 和多个 Run 可以并行。冲突代码用 Worktree/环境隔离，跨机器可靠唯一执行者可能需要真实锁、租约或 Scheduler。Markdown Owner 本身不能互斥；不默认开发多 Agent Orchestrator、Planner/Critic/Memory Agent、消息队列或数据库。

Human 即时停止需要真实进程/调度控制；仅能在 Checkpoint 读指令的 Harness 不能宣称即时控制。Agent 启动命令、模型服务、设备、本地路径与凭证等运行配置与科研语义解耦。更换 Harness 可能降低持续执行能力，须明确披露。

## 验收与限制

未来验证跨 Session 延续、实验持久执行、Human 介入与实际停机、预算限制、重复启动防护、异常恢复和 Kit 缺失。无人值守、自动开启 Session、硬资源限制、实时介入和并发安全均未在本次实现或验证。
