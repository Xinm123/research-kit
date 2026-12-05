# Agent-native Research Workspace — System Design

> 本文与 [PRINCIPLES](PRINCIPLES.md)、各项 Specifications 共同维护当前有效设计，随确认的设计变化修订。现有资源与使用入口见 [根 README](../../README.md)；实现接口、验证范围及历史交付事实见相应 [工具文档](../tool-interface.md) 与 [验证报告](../validation/acceptance-criteria.md)。设计要求不代表能力已经实现或验证。

## 1. 定位、范围与阅读方式

Agent-native Research Workspace 是 Human-directed、Agent-driven、Autoresearch-capable 的持久化科研工作空间。Human 决定科研方向和重大授权；Agent 自主理解问题、探索方法、设计实验、综合证据和维护科研知识；Workspace 保存可跨执行环境延续的科研资产。其目标是提高科研质量、效率和连续性，并保持低管理成本。

本设计源于原对话中已确认的九条 Principles、11 项 Detailed Specifications 及后续修订，并随后续确认的变更演进。文档按职责组织，保留已确认的能力、默认值、可选项、边界及验收要求。原始来源与恢复限制见 [SOURCES.md](SOURCES.md)；历史整理取舍见 [CONSOLIDATION.md](CONSOLIDATION.md)。

完整设计服务于系统建设和长期维护，不成为每个科研 Agent 的强制阅读材料。日常 Agent 通过项目内的 thin `AGENTS.md` 获取必要工作约定，按任务渐进式读取共享科研知识和执行状态。

| 文档 | 负责内容 |
|---|---|
| [PRINCIPLES.md](PRINCIPLES.md) | 九条完整原则、含义与验收方向 |
| [01 Human Interface](specifications/01-human-interface.md) | `RESEARCH.md` 七个逻辑模块、科研深度与阅读体验 |
| [02 Mainline & Branches](specifications/02-mainline-and-branches.md) | Track 身份、演进、共享与隔离 |
| [03 Research Roadmap](specifications/03-research-roadmap.md) | Milestone、证据标准、动态规划与权限 |
| [04 Research Memory](specifications/04-research-memory.md) | Notes、History、Decisions、滚动压缩与检索 |
| [05 Evidence & Experiments](specifications/05-evidence-and-experiments.md) | 实验设计、Run、产物、复现、评价和论文证据 |
| [06 Agent Interface](specifications/06-agent-interface.md) | Thin Instructions、上下文与能力选择 |
| [07 Autoresearch & HITL](specifications/07-autoresearch-and-hitl.md) | Mission、授权、预算、非阻塞介入与 Runtime 边界 |
| [08 Handoff & Resume](specifications/08-handoff-and-resume.md) | Rolling State、事实核查、跨环境恢复与接管 |
| [09 Project Structure](specifications/09-project-structure.md) | 最小/推荐结构、Existing Projects、`external/` 与命名 |
| [10 Research Kit](specifications/10-research-kit.md) | 独立可选共享资源、script-first 工具与演进 |
| [11 Integration & Validation](specifications/11-integration-and-validation.md) | 科研生命周期、场景、验收、MVP、Kit 建设与验证规划 |
| [COVERAGE.md](COVERAGE.md) | 原则、55 个子项和特别修订的覆盖检查 |
| [REVIEW.md](REVIEW.md) | 交叉一致性、文件检查与验证限制 |

<a id="architecture"></a>
## 2. 逻辑架构与反馈关系

```text
Human Researcher
  科研方向 · 讨论 · 授权 · 决策 · Review
             ↕
Research Agent（依托可替换的 Agent Harness）
  理解 · 推理 · 探索 · 规划 · 执行 · 分析 · 综合
             ↕
Persistent Research Workspace
  RESEARCH.md ── Human-first Interface
  AGENTS.md   ── Thin Agent Interface
  Shared Knowledge / Roadmap / Evidence / Code / Outputs
  Mission Contract / Rolling Execution State
             ↕
Compute / Storage / Scheduler / Environment

Independent Optional Research Kit
  Conventions / Templates / Tools / References / Examples
  按实际价值提供 Optional Skills 与其他扩展
```

这是职责关系，不是要求实现对应的软件层或创建完整目录树。科研循环由 Agent 的能力承担：Research Anchor 指引 Mainline、Roadmap 和近期优先级；Mission 在有效授权内连接目标与执行；文献、理论、代码与实验产生证据；分析形成 Findings、修订 Mainline 和 Roadmap；Tables & Figures、Paper Writing 使用同一套证据，并能反向暴露科研缺口。

Idea Generation、Literature Review & Paper Search、Coding & Experimentation、Tables & Figures、Paper Writing 是五类非线性科研活动。可以反复切换、并行或交叉进行，不要求阶段关卡、固定 Pipeline 或一阶段一 Skill。

<a id="terminology"></a>
## 3. 统一术语

| 稳定名称 | 本设计中的含义 |
|---|---|
| Research Anchor | 核心 Research Question、目标与研究边界；相对稳定 |
| Research Mainline / Mainline | 当前主要科研路线及科学与技术理解；可由证据修订 |
| Research Track / Track | 有持续研究与追溯价值的科研路线；身份独立于角色、路径及执行者 |
| Explore | 开放、通常轻量的探索；可尚无明确假设，不为每个临时 Idea 建对象 |
| Research Branch / Branch | 值得相对独立、持续投入的科研路线；不默认成为新项目 |
| Research Roadmap / Roadmap | 以科研问题、目标、依赖和证据标准组织的当前有效规划 |
| Milestone | 有独立科研价值的阶段性目标；完成由 Exit Criteria 与证据判断 |
| Research Mission / Mission | 目标导向的授权与执行单元；可跨多个 Track、Milestone、Session |
| Mission Contract | Mission 的目标、范围、权限、约束、预算、成功与停止条件 |
| Task / Execution Plan | 具体操作与近期执行安排；可由 Agent 根据证据调整 |
| Experiment Plan / Config | 分别指科学验证设计、可执行参数；不等同于一次执行 |
| Experiment Run / Run | 一次独立实验执行；具有唯一身份和实际执行记录 |
| Run Record | 实验事实、条件、Provenance、结果、产物与必要有效性信息的记录 |
| Finding / Claim | 分别指综合证据形成的当前发现、对外或论文中提出的科学主张 |
| Execution State | 当前必要恢复信息和最近已知执行状态；不是实时监控 |
| Checkpoint | 视语境区分 Scientific、Execution 与 Computational Checkpoint |
| Agent Harness / Runtime | 提供 Agent Session、工具调用、上下文、持续运行及执行控制的实际系统 |
| Research Kit / Kit | 跨项目复用的独立可选能力与资源集合；不是科研项目或中央控制系统 |

Track、Milestone、Mission、Run 与 Agent Session 的生命周期分别独立。Roadmap 与 Mission 为多对多关联，Mission 结束不等于 Milestone 达成；Run 完成不等于证据有效；证据有效也不等于假设获得支持。

<a id="responsibilities"></a>
## 4. 信息职责与权威来源

“一个权威来源”按信息职责理解，不是要求全项目只有一份文档。摘要、图表和论文可以引用同一事实，但不独立维护相互竞争的原始事实。

| 载体/组件 | 权威职责 | 边界 |
|---|---|---|
| `RESEARCH.md` | 当前科研理解、Human 阅读入口与实质导航 | 不承载完整日志、实验数据库或 Runtime 控制 |
| `AGENTS.md` | 稳定且精简的工作约定、授权边界与 Workspace Map | 不重复九条原则、动态知识或全部工具用法 |
| Roadmap | 当前科研目标、依赖、进展与 Exit Criteria | 不授予资源/操作权限，不是完整任务清单 |
| Research Notes | 按主题组织的深入科研分析和必要决策依据 | 不按 Session 累积流水账，不另建 Agent 私有科研知识库 |
| `research/HISTORY.md` | 经过编辑的科研演进及重要原因 | 不无限追加，不复制 Git History |
| Decision Record | 复杂重要决策当时的背景、证据、权限与理由 | 按需独立，不要求每次决策建文件 |
| Track Document | 某条路线的深入科研上下文 | 角色变化不要求搬目录；不复制整个项目 |
| Mission Contract | 当前有效目标及授权 | 不能由 Agent 创建 Mission 自行扩权 |
| `.agent/STATE.md` | 当前执行与恢复线索 | 只保存 Last Known State；不替代 Runtime 或科研知识 |
| Run Records / Raw Artifacts | 实际实验事实、原始结果、配置及来源 | 不能随解释变化而覆写历史事实 |
| `results.csv` 等汇总 | 从原始记录重建的比较视图 | 不是原始证据，不自动证明公平性或假设成立 |
| `README.md` | 项目介绍、环境、运行和复现入口 | 不成为第二份科研主页 |
| Tables / Figures / Paper | 分析与科学表达、主张和证据的联系 | 不另建独立科研知识体系 |
| Research Kit | 通用可复用能力 | 不存放项目专有科研知识、授权或运行状态 |
| Runtime / Compute | 实际 Session、Job、进程、资源和控制 | 不决定科学结论；文档不能代替执行机制 |

拆分文档时，明确每项信息的权威位置并更新相关链接；主页保留足以理解研究的综合表达。恢复时按信息类型查找证据、当前有效授权和实际运行事实，不能设置“任何情况下某个文件永远优先”的简单排序。

<a id="authority"></a>
## 5. 授权与决策

Agent 在所有科研层级拥有提议、质疑与分析权。提议权不等于决策权或执行权。

| 层次 | 内容 | 默认决策边界 |
|---|---|---|
| Strategic | 核心 Research Anchor、研究方向与重大目标变化 | Human 决定；明确预授权有效时按其范围执行 |
| Scientific | 假设、技术路线、Mainline、科学规划 | 默认 Flexible Mainline，在 Anchor 与授权内证据驱动自主演进；重要变化记录并汇报 |
| Tactical | 实验设计、探索策略、局部规划 | 在已有科学、操作及资源约束内自主 |
| Operational | 编码、检索、实验运行和常规组织 | 在实际工具权限与授权内自主 |

采用 Act directly / Act and report / Propose and confirm。重大正式评价变更、超出既有资源或操作权限、不可逆操作、对外发布等，必须有相应 Human 确认或明确预授权；不得将“科学上值得做”当作已经获准执行。Human 可决定投入和方向，科学结论仍必须依据证据，不能因 Human 偏好隐瞒负面结果。

授权逻辑包含 Scientific Scope、Decision Authority、Operational Authority、Resource Authority。操作还受到 Harness/环境实际权限限制。模式切换、更换 Agent、建立 Branch、创建新 Mission 或迁移机器均不自动扩大授权或重置预算。授权无法核实时，仅暂停受影响操作。

<a id="defaults"></a>
## 6. 默认与可选

| 维度 | 默认 | 按实际需要扩展 |
|---|---|---|
| 最小入口 | `RESEARCH.md` + `AGENTS.md` | 新项目实际推荐另有 `README.md`、`.gitignore` 与 Git |
| 知识与规划 | 先内嵌，主题化、局部修订 | 独立 Note、Track、Roadmap、Decision、目录 |
| 执行状态 | 无恢复需求可不创建；单活跃 Mission 默认合并 Contract 与 State | 独立 Contract、多 Mission 状态 |
| HITL | 非阻塞；仅等待依赖 Human 决策的工作 | 没有独立、有价值、已授权工作时合理暂停 |
| 科研组织 | Shared Core, Selective Isolation | 冲突时使用 Worktree、独立环境或真实协调机制 |
| Existing Projects | Non-invasive Adoption | 授权内渐进重构；明确授权全面重构 |
| 工具 | Agent 原生能力、现有工具优先；script-first | Kit、Runner、CLI、薄 Runtime 扩展按需求引入 |
| Skills | 普通可选资源，可为零 | 有明确复用价值时提供；不要求阶段覆盖 |
| 外部代码 | 按需 `external/`，Clone + Git Ignore | Submodule、Fork、Patch、Vendoring 或项目外共享 |
| 持续执行 | Native Harness 优先 | 持久实验 Job；原生能力不足时才考虑薄 Launcher |
| 数据基础设施 | 普通开放文件、Git 和已有存储 | 不默认引入数据库、RAG、知识图谱、Orchestrator |

<a id="status"></a>
## 7. 状态、证据与生命周期边界

各词汇的完整定义由所属规范维护：

- [Track Role / Maturity / Activity](specifications/02-mainline-and-branches.md#s02-2)：科研角色、认知成熟度和是否投入相互分离。
- [Milestone Progress / Outcome / Evidence Maturity](specifications/03-research-roadmap.md#s03-2)：推进完成不代表正面结论；不强制三套字段。
- [Run execution / evidence validity / scientific outcome](specifications/05-evidence-and-experiments.md#s05-3)：进程成功、证据有效与假设成立分别判断。
- [Mission Lifecycle / Execution Status](specifications/07-autoresearch-and-hitl.md#s07-5)：Planned、Active、Paused、Completed、Stopped 与 Job 状态不同。
- [Recovery Outcome](specifications/08-handoff-and-resume.md#s08-5)：Ready、Partially Ready、Blocked 只评价当前恢复结果，不新建状态系统。
- [Verification Levels / Delivery Completion](specifications/11-integration-and-validation.md#s11-4)：V0–V3 与 Design Complete / MVP Usable / Research Validated 分别表达验证与交付成熟度。

知识可随证据修订；重要历史与原始证据保留。`RESEARCH.md`、`HISTORY.md`、Roadmap 与 State 均不无限追加。薄指令和渐进读取约束的是必要上下文成本，不限制有价值知识的科学深度或长期积累规模。

## 8. MVP 范围与能力边界

完整设计覆盖九条原则和全部详细规范。MVP 是 Minimum Viable Research Architecture，主要依靠 Agent、持久化知识和工作约定实现能力；不要求为每种能力开发专用软件，也不实现所有可选组件。

MVP 的推荐交付包括完整设计、精炼 Conventions 与核心 Templates、最小与实验型 Examples、两个核心工具及 Validation Resources。具体清单、Non-goals 与 Kit 建设与验证规划见 [11.5](specifications/11-integration-and-validation.md#s11-5)。实际完成情况与验证范围见 [验收记录](../validation/acceptance-criteria.md) 及其引用的报告。

科研可恢复、预算受到约束、长程自主和非阻塞 HITL 都是已确认的目标能力。文档能保存其语义与恢复基础，但无法单独保证无人值守执行、自动开启 Session、即时停机、跨机器互斥或硬性资源限制。实际能力必须在选定 Agent、Harness、环境和资产条件下验证。

## 9. 长期维护约定

本文件维护共同术语、整体边界与导航；各 Specification 维护所属细节；Principles 保留完整设计依据。来源、整理、覆盖、审查与验证材料保留其所述阶段的历史事实，不自动代表后续版本已经通过验证。一个设计变化涉及多份文档时，应同时检查职责、授权、状态、证据和验收影响，避免各文件独立漂移。

普通模板优化、工具修复与重大架构变更应区别处理。重大变更需重新检查九条原则并更新权威设计。资料恢复不足或未来实现尚未决定的细节应明确记为未知/待实现，不以看似完整的字段或工具接口填补。
