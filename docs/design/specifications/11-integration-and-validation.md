# Specification 11 — Integration & Validation

> 本章定义验证要求、实施里程碑与完成标准；实际完成情况及证据范围见 [验收记录](../../validation/acceptance-criteria.md) 与相应验证报告。不把设计走查、虚构示例或文件存在当作系统能力已经实现的证据。

[整体设计](../DESIGN.md) · [来源 S11](../SOURCES.md#s11) · [I01 覆盖检查](../COVERAGE.md) · [I01 审查结果](../REVIEW.md)

<a id="s11-1"></a>
## 11.1 End-to-end Research Lifecycle

采用 **Non-linear Research Lifecycle + Evidence-driven Evolution + Unified Research Workspace**。科研由问题、证据与科学价值驱动，不是固定流水线、任务完成率或单指标优化。

| 科研活动 | 典型知识与资产及反馈 |
|---|---|
| Idea Generation | 问题价值、候选 Idea、可行性与 Anchor；可没有成熟 Mainline |
| Literature Review & Paper Search | 来源、比较与综合、Gap；可改变问题理解和方法选择 |
| Coding & Experimentation | 实现、配置、控制实验、Run 与证据；可支持/反驳假设 |
| Tables & Figures | 分析、统计与科学表达；可暴露异常、比较问题和机制缺口 |
| Paper Writing | 论证、贡献与主张；可反向要求新文献、实验或理论分析 |

这些活动可反复、交叉或并行出现。五阶段不决定目录、Skill 覆盖、必须软件模块或阶段闸门。Roadmap 根据知识演进，Branch 自然参与，Human 任意阶段可介入，Autoresearch 直接复用同一科学知识与执行上下文。

从新意图或 Existing Project 开始，Agent 理解资产和授权，选择研究活动，记录事实、综合分析、修订 Mainline/规划，再推进或结束。结束由科学目标、证据和有效停止条件判断。无需生命周期管理器、额外文件或独立科学工作流引擎。

原对话的 LLM Agent 上下文管理项目属于虚构架构走查；其数值、Run、Mission 和科学结论不作为真实验证证据。本设计保留其解释的机制与验收意图，不复制为已存在的项目。

<a id="s11-2"></a>
## 11.2 Interactive & Autoresearch Scenarios

采用 **Seamless Collaboration + Bounded Autonomy + Shared Research Context**。Interactive、Delegated、Autoresearch 的区别是 Human 参与程度与明确获准的自主范围；不是三套知识系统，不要求配置切换。

以下九个已确认场景均为未来待验证项。A–I 沿用原场景编号，不新建协作状态系统。

| 场景 | 核心通过要求 | 当前验证状态 |
|---|---|---|
| A — Interactive Research | 深入讨论可直接形成共享假设、竞争解释与科学认知；不强制 Mission/Session Summary | 待验证 |
| B — Interactive → Autoresearch | 以现有知识建立明确目标和预算的 Mission，无需重建/复制背景；切换不自行扩权 | 待验证 |
| C — Long-horizon Autoresearch | 根据新证据设计后续研究、重评路线、遵守预算/停止条件；成果不以运行时长或实验次数评价 | 待验证 |
| D — Human Intervention | Human 改重点时只调整受影响计划，核实 Job 实际控制结果；同目标可保留 Mission ID | 待验证 |
| E — Non-blocking HITL | 未授权决策所依赖活动等待；独立、有价值、已授权工作继续，无此工作则合理暂停 | 待验证 |
| F — Parallel Research Tracks | Mainline/Branch 共享知识证据，必要执行隔离；科学并行不要求多 Agent | 待验证 |
| G — Autoresearch → Interactive | Human 可直接讨论最新科学认识；不手动导入知识，不默认停止全部后台实验 | 待验证 |
| H — Scientific Disagreement | 尊重 Human 方向与资源决定，同时独立指出证据不足、反面结果和主张边界 | 待验证 |
| I — Unattended Research | 在实际 Runtime 支持范围持续研究或可靠恢复，明确 Agent 持续与 Job 持续的区别 | 待验证 |

Scientific Parallelism 可以是一名 Agent 交替推进多路线；Execution Parallelism 则需处理实际并发、代码冲突、Owner、预算与重复执行。不因第一种能力存在而宣称第二种已安全实现。

无需 `AUTORESEARCH.md`、`INTERACTIVE.md`、`MODE.yaml`、`HUMAN_REQUESTS.md`、`APPROVALS.md`、`SESSION_LOG.md` 或独立模式控制器。知识由主页/Notes，规则由 `AGENTS.md`，目标由 Roadmap，授权由 Contract，恢复由 State，待决事项由 Attention Required，历史由 History/Decision，实际任务由 Runtime 承担。

<a id="s11-3"></a>
## 11.3 Continuity & Portability Validation

采用 **Workspace-based Continuity + Verified Recovery + Environment-independent Research**。覆盖跨 Session、Agent、Harness、机器、环境五层迁移，并检查 Scientific、Decision、Execution、Computational、Environment 五类连续性，分别见 [Specification 08](08-handoff-and-resume.md)。

| ID | 场景 | 核心通过标准 | 当前状态 |
|---|---|---|---|
| CV-01 | Cold-start | 无历史对话仍理解当前问题、主线、证据并合理继续，普通无 Mission 项目也适用 | 待验证 |
| CV-02 | Cross-session | 恢复 Mission 身份、进展、有效授权及累计/在途预算；不无意重跑 | 待验证 |
| CV-03 | Cross-agent | 独立 Agent 可接管科学研究，继承证据但可重评旧解释 | 待验证 |
| CV-04 | Cross-harness | 保持科学语义和开放记录，重新核实权限、工具和执行能力 | 待验证 |
| CV-05 | Cross-machine | 必要资产可访问、迁移或重获，不以 Git Clone 成功代替完整恢复 | 待验证 |
| CV-06 | Remote Compute | Agent 换位置仍可核查/接管原机器活跃 Job；不可访问时明确 Unknown | 待验证 |
| CV-07 | Unexpected Interruption | 不依赖退出前生成 Handoff，从已持久资产和实际事实恢复并说明缺失 | 待验证 |
| CV-08 | Stale Context | 识别旧 State、预算或方向冲突，核实并修正，不盲从旧 Next Action | 待验证 |
| CV-09 | Missing Research Kit | 基础科学理解和可用分析继续；真正依赖 Kit 的正式实验明确恢复版本要求 | 待验证 |
| CV-10 | Concurrent Resume | 核实 Owner 和原执行者，避免无意重复；真实互斥依赖实际协调机制 | 待验证 |
| CV-11 | Missing Artifacts | 报告缺失证据、可恢复范围与主张影响，局部阻塞不无条件阻塞全项目 | 待验证 |
| CV-12 | Environment Reconstruction | 恢复当前任务所需代码、数据、模型、依赖、配置和访问，并验证兼容性 | 待验证 |

恢复过程统一为 Read → Verify → Reconcile → Reassess → Continue。若保存 `Run: Running` 而 Job 已结束则获取结果；服务器无法访问则 Unknown；记录预算遗漏需核查消耗；产物不存在需披露；代码有本地修改需恢复实际代码。不能仅用某文件的静态优先级解决不同职责的冲突。

观察恢复质量时同时评价科学理解、决策依据、实际执行核查、读取/时间/Token 成本、Human 重讲背景、冗余工作、证据完整性与下一步科学价值。不预设所有项目统一时间/Token 上限。Ready / Partially Ready / Blocked 评价当前恢复结果，不是新增 Mission 状态。

不默认建设 Handoff Management、Agent Memory Sync、迁移平台、中央执行数据库、Session Archive 或专用 Recovery Agent。实际瓶颈出现时才考虑最小脚本。

<a id="s11-4"></a>
## 11.4 Architecture Acceptance Criteria

采用 **Principle-driven Acceptance + Scenario-based Validation + Real Research Evaluation**。验收分四方面：Principle Compliance、Functional Capability、Research Experience、Operational Reliability。

### Principles 覆盖与系统一致性

九条原则的完整含义在 [PRINCIPLES.md](../PRINCIPLES.md)，责任映射在 [COVERAGE.md](../COVERAGE.md)。不是九条原则对应九个软件模块，也不应在每个 `AGENTS.md` 重复它们。

重点检查九组张力：丰富知识与薄上下文、Human 控制与 Agent 自主、稳定 Anchor 与动态 Mainline、知识积累与核心文档膨胀、事实权威与多阅读视图、复现严谨性与低维护、推荐结构与 Existing Projects、共享 Kit 与项目独立、长程自主与 Human 介入。处理方式分别是渐进检索、分层授权、证据演进、滚动压缩、引用与综合、渐进严谨/自动记录、非侵入式默认、可选依赖、持久 Contract 与实际 Runtime Control。

### Functional Acceptance Matrix

18 项是系统级验收目标，不要求每个科研项目日常维护十八份测试记录。

| ID | 能力 | 通过要求 | 当前状态 |
|---|---|---|---|
| AC-01 | New Project | 从科学意图建立最小有效项目，可继续科研 | 待验证 |
| AC-02 | Existing Project | 默认非侵入式，继承已有资产和科研认识 | 待验证 |
| AC-03 | Authorized Refactoring | 重构后保留证据、实验语义和连续性 | 待验证 |
| AC-04 | Human Interface | 一个默认入口能理解当前科学问题与进展 | 待验证 |
| AC-05 | Interactive Research | 科学讨论直接形成共享知识 | 待验证 |
| AC-06 | Autoresearch | 在授权内依证据自主推进科学目标 | 待验证 |
| AC-07 | HITL | 支持 Human 介入、实际控制和非阻塞等待 | 待验证 |
| AC-08 | Explore & Branch | 独立探索、整合与主线演进可行 | 待验证 |
| AC-09 | Roadmap Evolution | 规划随证据调整，保护完成标准与授权 | 待验证 |
| AC-10 | Research Memory | 持续综合、压缩、保存负面结果与决策理由 | 待验证 |
| AC-11 | Evidence Traceability | 核心科学结论可定位原始证据和实际条件 | 待验证 |
| AC-12 | Reproducibility | 关键实验实际条件可恢复，并按主张要求实测复现 | 待验证 |
| AC-13 | Tables & Figures | 正式图表与分析、原始证据保持联系并可重建 | 待验证 |
| AC-14 | Paper Writing | 科学论证和主张与证据一致，写作反馈科研 | 待验证 |
| AC-15 | Handoff & Resume | 跨 Session、Agent、Harness、机器/环境合理恢复 | 待验证 |
| AC-16 | Research Kit | 多项目复用、独立演进、基础工作不依赖在线 Kit | 待验证 |
| AC-17 | Progressive Expansion | 依需求扩展也能合并简化，无强制空结构 | 待验证 |
| AC-18 | Failure Recovery | 正确处理异常、缺失、陈旧状态与重复执行风险 | 待验证 |

### Research Experience 与可观察指标

Human 应可表达意图、从主页理解、深入讨论、描述目标与授权、随时介入、更换 Agent 而少重讲背景。Agent 应以少量稳定指令获得方向，按需获取知识，独立选择行动、使用透明工具、局部维护并可靠恢复。

观察 Context Recovery Cost、Human Re-explanation Cost、Research Maintenance Cost、Unintended Duplicate Work、Evidence Coverage、Reproduction Success、Autonomous Progress、Knowledge Consistency、Structure Complexity。可在相近任务与资源条件下比较普通 Agent 方式和 Workspace 方式，但不设跨项目统一阈值；目标是实际质量、效率与连续性，不是文件数、运行时长或实验数。

### Critical Requirements

科研诚信、授权、正式评价完整性、重要证据保护、核心方向、恢复事实真实性、资源连续性和发布权限是严格要求。不可伪造结果/引用、擅自扩范围/预算、静默更改评价以获取好结果、未经授权丢失原始证据、静默改 Anchor、把 Unknown 当已确认、切 Session 重置预算或未经授权发布。

阅读时间、指令行数、初始化速度与工具便利性是优化目标，不能为其牺牲上述要求。试用版本也不放宽这些边界。

### 验证等级

| 等级 | 内容 |
|---|---|
| V0 — Design Validation | 原则覆盖、架构一致性、职责边界和设计完整性 |
| V1 — Component Validation | 核心模板、工具、汇总及必要文件操作 |
| V2 — Scenario Validation | 初始化、协作、Autoresearch、Branch、中断及跨环境接管 |
| V3 — Real Research Validation | 真实科研长期使用，评价质量、效率、连续性和开销 |

真实科研价值须由 V3 支持。虚构示例或组件测试不能替代科学判断和协作体验的场景/Human 评价。确定性工具用普通测试；不默认开发评估平台、Agent Benchmark Framework 或 Validation Agent。

### 原设计 System Acceptance Checklist（20 项，均待实际验证）

- [ ] Human 有有效默认科学入口。
- [ ] Agent 自主推进授权内科研。
- [ ] Interactive 与 Autoresearch 自然切换。
- [ ] Human 介入不造成无意义全局阻塞。
- [ ] Mainline 随证据演进。
- [ ] Explore/Branch 可持续推进与整合。
- [ ] Roadmap 以科学目标和证据为基础。
- [ ] 科学主张有可靠证据及明确局限。
- [ ] 知识共享且避免不必要重复维护。
- [ ] 重要历史、决定及负面结果得到保存。
- [ ] 核心实验可追溯并按要求实际复现。
- [ ] 文档支持综合、压缩和渐进读取。
- [ ] 新 Session 与不同 Agent 可接管。
- [ ] 跨机器/环境恢复必要资产。
- [ ] Mission 授权与预算连续。
- [ ] 意外中断后核实并恢复执行。
- [ ] `AGENTS.md` 保持 Thin。
- [ ] 结构按需扩展并可简化。
- [ ] Research Kit 可选且松耦合。
- [ ] Existing Project 可非侵入式接入和授权重构。

该清单保留验收意图，未勾选表示未执行实际验证，不能因为设计文档已覆盖而改成通过。

<a id="s11-5"></a>
## 11.5 MVP & Implementation Roadmap

采用 **Complete Design, Minimal Implementation, Practice-driven Evolution**。区分完整 Design Scope、首版 MVP Scope 和后续 Evolution Scope。

### MVP 的能力和实现方式

Agent-native Research Workspace v0.1 是 Minimum Viable Research Architecture。Idea、文献综合、Mainline/Branch、Roadmap、Memory、HITL 与恢复等能力，主要来自 Agent + 持久化知识 + 合理约定，通常不需各建软件模块。

MVP 必须有 Human-first `RESEARCH.md`、thin `AGENTS.md`，支持新项目、Existing Project 非侵入式接入与授权重构、Adaptive Mainline、Explore/Branch、科学规划、Curated Memory、Evidence/Run Records、Interactive、授权内 Autoresearch、非阻塞 HITL、持久化恢复、Kit 复用及必要资产跨机器可移植。

这里“支持”指具有设计、实际工作资源与实现路径，并经适用场景验证，不表示每种能力开发专用软件。实际无人值守、自动 Session 延续、资源硬限制和多 Agent 并发安全，须在所选 Runtime 单独验证，不能只凭文档宣称支持。

### 推荐首版交付

| 交付组 | 推荐内容与约束 |
|---|---|
| System Design | `docs/design/DESIGN.md`、`PRINCIPLES.md`、11 项 Specifications；完整统一，非聊天拼接 |
| Core Research Resources | Kit `README.md`；精炼 Conventions；`AGENTS.md`、`RESEARCH.md`、`README.md`、`.gitignore`、`STATE.md`、`run.yaml` 模板 |
| Minimal Research Tools | `record_run.py` 与 `collect_results.py`，失败、缺失、重复 ID 与原始记录保护测试 |
| Research Examples | minimal-project 四文件；experimental-project 展示知识、Track、证据、Mission、HITL、Handoff |
| Validation Resources | `docs/validation/acceptance-criteria.md`、`validation-scenarios.md`；工具测试与真实试用 |

Note、Track、Roadmap、History、Decision 模板可按需提供，不要求每对象模板。额外 Python 依赖确实出现时再引入包/环境定义。示例须区分虚构科学内容与真实执行测试数据；人工构造项目不能证明科学能力已验证。

### MVP Non-goals

不默认开发 Research Web Dashboard/管理平台、Workflow Engine、中央 Knowledge Database、RAG/向量数据库、Knowledge Graph、Multi-Agent Orchestrator、自定义 Skill System、统一 `research` CLI、Template Sync、中央 Project Registry、定制 Experiment Tracking Platform 或 Custom Agent Harness。

Session Launcher 仅在原生 Runtime 不足且有明确自动延续需求时考虑；Distributed Resource Coordinator 仅在真实并发需求出现时考虑。以上并非永久禁止，后续引入须由实际科学瓶颈证明必要。

### Kit 建设与验证规划（维护参考）

I01–I06 标识 Kit 自身的建设、验证与交付里程碑，用于维护和历史追溯，不是使用 Kit 开展科研的阶段或前置条件。

| ID | Milestone | Exit Criteria |
|---|---|---|
| I01 | Design Consolidation | 九条 Principles 与 11 项 Specifications 完整统一，术语一致，后续修订落实 |
| I02 | Core Research Kit | 基础结构、精炼约定和核心模板可用于初始化/接入项目 |
| I03 | Example-driven Validation | 最小与实验型示例体现同 Workspace 的自然科研协作 |
| I04 | Minimal Tool Implementation | 事实可靠记录、汇总可重建、失败明确可见，必要测试通过 |
| I05 | Real Research Pilot | 真实 AI/ML 项目产生科学进展，验证关键场景 |
| I06 | Refinement & Release | 根据实际问题修订和精简，交付相应验证版本与能力边界 |

这些里程碑不是严格串行门槛。I01 后可根据设计手动组织研究，I02 后可早期真实试用，不等待全部工具完成；真实反馈可反向修订模板和工具。

### Real Research Pilot 与 Design Evolution

首轮试用宜有明确尚未解决问题、多个候选路线、文献与代码、多轮可控实验、适度科学深度以及更换 Session/Agent 的机会；初期不同时叠加昂贵多机训练、复杂并发与大规模迁移。后续至少用一个 Existing Project 验证接入和按需重构，不能只验证从零项目。

正常开展科学工作并观察价值，结合 Interactive、明确预算的自主 Mission、中途交接与必要迁移。评价 Scientific Quality、Research Autonomy、Human Experience、Knowledge/Evidence Quality、Continuity、Overhead 和 Extensibility，不只跑预排测试。

仍需真实验证的主要风险是：Harness 长程能力、资源强制落实、并发冲突、知识综合质量、渐进读取成本、过度解释结果、跨机器资产恢复，以及管理开销。普通模板优化/工具修复与重大架构变化区分；重大变化回查九原则并维护权威设计。

### 三种交付完成状态

| 完成层次 | 含义 |
|---|---|
| Design Complete | 已确认原则与详细设计完成整合 |
| MVP Usable | 核心资源、工具和基本适用场景完成，可投入实际科研 |
| Research Validated | 真实项目证明价值并完成相应可靠性验证 |

设计完整不代表无人值守已可靠，示例成功不代表适用所有科研项目。后续发布应明确经过哪种环境、场景与科学任务的验证，保留失败和限制，不扩大未经证实的能力声明。
