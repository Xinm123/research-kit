# Specification 10 — Research Kit

> 已确认设计整合。Independent Kit, Independent Projects, Optional Capabilities。

[整体设计](../DESIGN.md) · [来源 S10](../SOURCES.md#s10) · [MVP 交付范围](11-integration-and-validation.md#s11-5)

> 本章维护 Kit 的现行设计。现有资源见 [根 README](../../../README.md)，工具接口见 [工具文档](../../tool-interface.md)。[I02–I04 实施报告](../../validation/implementation-report.md) 与 [入口集成报告](../../validation/entrypoints-integration-report.md) 保留各自阶段的实际交付、检查及未验证范围。

<a id="s10-1"></a>
## 10.1 Research Kit Architecture & Responsibility

Research Kit 是独立、跨项目共享的科研资源集合，不是强制工作流、Skill Collection 或科研管理平台。Agent 仍是科学推理与活动的主体，Project 是科学知识、证据、授权和执行连续性的载体。

Kit 可提供 Conventions、Templates、Tools/Scripts、References、Examples，以及有实际价值的 Optional Skills 和 Runtime Utilities。逻辑资源类别不要求全部目录存在，也不要求实现五阶段功能。

通用方法/工具与项目专有内容分开：跨项目可复用经验可提炼到 Kit；具体问题、Mainline、Notes、数据/结果、Run、Mission、State 与当前计划留在 Project。使用方式包括 Reference（按需阅读）、Instantiate（根据上下文生成项目资产）、Invoke（调用独立工具）；形成正式科学依赖时另明确 Depend 关系。

Kit 缺失不应使 Agent 无法理解项目、讨论科学、读取已有证据或恢复 Mission。项目代码的真实依赖仍需满足；正式实验若依赖 Kit 工具则恢复对应版本，不能以“可选”免除科学依赖。

<a id="s10-2"></a>
## 10.2 Research Conventions & Reusable Templates

分开 System Specifications（完整设计）、Research Conventions（提炼的通用参考）、Project Instructions（必要工作约定）和实际项目知识。完整设计可丰富深入，但不自动成为所有 Agent 的常驻材料；通用约定按需读取，项目 `AGENTS.md` 保持 Thin。

Kit 的基础资源包括 `README.md`、`conventions/RESEARCH_CONVENTIONS.md`，以及 `AGENTS.md`、`RESEARCH.md`、`README.md`、`.gitignore`、`STATE.md`、`run.yaml` 六个核心模板。Note、Track、Roadmap、History、Decision 模板按实际价值提供，不要求每种对象一份。

模板约束程度按用途区分：科学文档是表达与结构参考，不能机械填空；Run Record 可适当结构化以便自动处理；State 只生成实际恢复所需信息。`RESEARCH.md` 保留七模块逻辑和深度自由；`AGENTS.md` 提炼必要原则，不逐条复述九条。

Instantiation 不等于复制空文件。Agent 根据研究阶段、真实资产与已有约定适配；Existing Project 先整合，避免覆盖原指令。Examples 展示高质量使用方式，不能把虚构数据当作验证结果。

Kit 更新不自动同步或覆盖项目文件；模板是起点，不是中央配置。项目中的实际约定独立演进，必要时选择性采纳更新，不开发模板同步系统或增加大量必读文件。

<a id="s10-3"></a>
## 10.3 Research Tools, Scripts & CLI

采用 **Mechanics Automation + Existing-tool Reuse + Script-first Architecture**。工具自动化可确定的机械工作，不替代实验设计、证据有效性、科学解释或 Mainline 判断。Agent 原生能力、已有搜索/引用/分析工具优先，不为每个科学动作新建软件模块。

两个核心工具分别负责运行事实记录与结果汇总。下表定义职责与边界；具体接口和实现限制见 [工具接口文档](../../tool-interface.md)，验证范围见 [验证报告](../../validation/implementation-report.md)。

| 工具 | 最小职责 | 边界 |
|---|---|---|
| Run Record Utility — `tools/record_run.py` | Run ID、命令、时间、退出/中断、Git Revision/Working Tree；可获取配置、环境、资源事实；结果与产物引用 | 不保证任意黑盒程序的完整真实配置均可捕获；缺失明确标记；不作科学解释 |
| Result Aggregator — `tools/collect_results.py` | 读取 Run Records/Metrics、提取基本字段、状态筛选、缺失报告、生成可重建 CSV | 不改写原始记录，不自动判定假设成立、公平可比或统计等效 |

Experiment Runner 可轻量可选，与科学代码解耦。Manual、Wrapper、Native 是三种可共存接入方式：已有记录手动补足必要信息；外包装捕获运行事实；科研代码原生输出更完整配置和指标。工具不可获取的信息不能凭推断填成确定事实。

工具接口应简单、透明、可组合、可替换，支持普通脚本独立运行，不要求统一框架。正式实验实际依赖的工具版本须记录并可恢复。通用采集/汇总可放 Kit，项目特定分析、图表表达和科学逻辑留在 Project。

工具测试重点包括失败/中断、缺失字段、重复 Run ID、原始记录保护与汇总正确性；不以成功路径示例代替失败处理验证。具体命令行参数、字段 Schema、依赖、唯一 ID 机制和版本追溯方式由工具接口文档说明，尚未实现的能力明确披露。

初期 **Script-first, CLI-later**，暂不开发统一 `research` CLI。只有实际共享脚本数量、调用和复用瓶颈证明有必要时再引入。工具是增强，不是初始化或日常科学工作强制依赖。

<a id="s10-4"></a>
## 10.4 Reference Resources & Optional Skills

采用 **Curated References + Native-first Capabilities + Optional Skills**。Kit 组织高价值可复用的科学方法、经验与参考，不建设通用科研百科，也不追求分类/资源/Skill 覆盖率。

主题化、简洁导航、链接与按需检索优先。可链接外部方法、规范和优秀实践，按必要性获取并保留来源/适用范围；不为追求数量囤积材料。资源需持续综合、更新和精简，来源于真实项目的通用经验才逐渐沉淀。

Skills 与 Tools、Scripts、References、Templates 一样是普通可选资源，没有特殊架构地位。允许零自定义 Skills，一个 Skill 跨阶段，某阶段无 Skill，或 Agent 直接组合工具完成研究。不建设独立 Skill Router、不要求阶段映射、强制加载或固定 Pipeline。

项目专有知识不搬到 Kit 充当共享规范；通用经验提炼不携带具体项目的状态、权限或未验证结论。Agent 依据目标与实际价值选择资源，不能因 Kit 提供能力而自动获得执行授权。

<a id="s10-5"></a>
## 10.5 Kit Organization, Integration & Evolution

采用 **Independent Kit + Loose Integration + Incremental Evolution**。推荐独立轻量 Git Repository，默认普通本地 Clone；具体安装位置可由显式路径提供，可选 `RESEARCH_KIT_HOME`，不要求全局指令、包管理器、注册服务或固定全局路径。

可能逐步形成的资源结构为：

```text
research-kit/
├── README.md
├── docs/design/              # 现行系统设计及历史来源、审查材料
├── docs/validation/          # 验收资源、阶段报告与验证证据
├── conventions/
├── templates/
├── tools/
├── references/               # 按需
├── examples/
├── entrypoints/              # 三份独立协作入口；见 10.6
├── skills/                   # 完全可选，可以不存在
└── tests/                    # 工具及必要文件操作测试
```

此树描述资源职责与按需扩展，不要求一次创建所有目录。不同 Harness 通过薄适配发现/读取资源，科学语义保持稳定。环境独立管理，不强制项目与 Kit 共用 Python 环境或依赖；仅真实依赖进入项目的复现条件。

| 集成关系 | 版本与独立性处理 |
|---|---|
| Reference | 按需读，不因此强制锁定全部 Kit |
| Instantiate | 生成后成为项目资产，选择性采纳后续变化 |
| Invoke | 工具独立调用，记录影响科学结果的实际版本 |
| Depend | 形成正式科学依赖时，保留实际 Commit/Release 和必要环境/代码 |

Kit 与 Project 独立演进，不自动改写所有项目、不中央控制项目配置。共享 Kit 修改有独立授权边界：获准改某项目不自动获准改变所有项目共用资源。可先在项目内形成有效做法，再按授权提炼通用能力。

演进由实际科研瓶颈、复用收益与验证证据驱动。普通模板优化、工具修复与核心架构改变分开；重大变化回查九条 Principles 和权威设计。无需中央项目注册、自动模板同步、自定义 Skill 系统或完整平台。

<a id="s10-6"></a>
## 10.6 Collaborative Conversation Entry Documents

本节系统整合后续确认的 10.6.1–10.6.5。三个入口分别服务 Kit 演进、新科研项目形成、已有科研项目演进；它们是开启持续协作的普通文档，不是三个专用 Agent、固定 Workflow 或新增 Runtime。完整设计留在本规范，入口只提供独立启动所需的背景、目标、协作方式与边界。

<a id="s10-6-1"></a>
### 10.6.1 Collaborative Conversation Architecture

采用 **Conversation-driven + Proactive Thinking + Progressive Confirmation + Incremental Execution**。Agent 主动独立分析、提出值得讨论的问题、质疑假设、比较方案并给出有理由的建议。Human 不必预先指定所有主题、任务或完整科研设计。先提供实质价值，再补充真正影响工作的缺失信息，不以问卷代替思考。

根据实际意图按主题深入，可先做局部、跨组件或整体分析；不强制逐项走完议程。重要决策逐步形成共识，不一次抛出完整方案等待整体批准，也不反复审批普通低风险细节。Human 可随时改变讨论深度、加快收敛、调整范围或明确委托；已有确认与授权应继承，不因更换 Session 重新审批。

区分讨论、设计决策与执行权限。**设计确认不自动构成实施授权**；实施需已有适用授权或另获得缺失授权。明确预授权有效时按范围自主执行，不以入口默认 discussion-first 撤销 Human 当前指令。讨论与授权实施可交替推进，成熟部分无需等待所有主题讨论完毕；等待一个决定只阻塞依赖它的工作，不制造无价值任务。

首次响应应在可用资源的有限检查后，给出对当前意图的理解、有依据的观察、重要不确定性以及最值得深入讨论的主题。已给定具体问题就直接深入；开放意图则主动提出有价值的讨论起点。默认不生成完整最终设计、长问卷、全目录树或大规模修改。

<a id="s10-6-2"></a>
### 10.6.2 Research Kit Evolution Entry Document

文件：[entrypoints/optimize-research-kit.md](../../../entrypoints/optimize-research-kit.md)。采用 **Architecture-aware Evolution + Critical Collaboration + Evidence-driven Improvement**。

- 支持 Principles & Philosophy、Architecture & Design、Resources & Interfaces、Tools & Implementation 四层；Focused、Cross-component、Comprehensive 三种范围可随实际问题调整。
- 先理解 Kit README 与相关权威设计，再按主题读约定、模板、工具、测试、示例和验证。区分设计意图、实际实现、真实使用反馈，不能把设计声明、虚构示例或旧报告当作当前能力证据。
- 区分 Implementation Bug、Design Defect、Missing Capability、Unnecessary Complexity；问题原因决定修复、重审设计、扩展、简化、合并、替换或移除。优化目标是科学价值、使用体验、Agent 效能、证据可靠性和低开销，不是资源数量。
- 现行设计是权威基准，但可提出原则及架构的根本修订。说明新需求/证据、冲突、影响及更轻替代，重要改变由 Human 确认或适用明确预授权决定。未确认的新提议不冒充现行规范。
- 必要时主动开展针对性外部研究，评估来源、实际证据、适用性与复杂性；不机械追随其他框架。
- 已授权实施按影响同步 `PRINCIPLES.md`、`DESIGN.md`、相关规范、Conventions、Templates、Tools、Tests、README、Entrypoints 和 Validation；只更新真正受影响的内容。Kit 修改权限不隐含修改使用它的其他项目权限。

首次响应应概括实际 Kit 架构与 Human 意图，指出有依据的初步问题和机会，建议首个深入主题；不要求 Human 先回答“想优化哪里”，也不未经授权全面实施。

<a id="s10-6-3"></a>
### 10.6.3 New Research Project Entry Document

文件：[entrypoints/initialize-research-project.md](../../../entrypoints/initialize-research-project.md)。采用 **Research-first Initialization + Collaborative Scientific Discovery + Progressive Project Formation**。

Scientific Initialization 是核心，Workspace Initialization 为其提供基础。支持模糊兴趣、观察、具体问题、技术 Idea、参考论文、早期证据、成熟方案和明确自主科研目标等不同起点；不强制回到 Idea Generation，也不要求 Human 先填成熟 RQ、Gap、Hypothesis 和 Contribution。

Agent 主动分析问题价值、已有研究、可能缺口、候选假设、机制、技术路线、竞争性解释、验证策略与资源可行性，可深入数学、算法、模型和评价细节。区分假设、机制解释和能区分解释的实验；性能提高不能直接证明机制。主动针对性调研文献、核查相近工作及 novelty/gap，引用实际阅读来源，区分有依据的缺口、可能缺口与未知创新性；未找到论文不等于全新。

早期不锁定 Research Question、Mainline、方法或论文贡献。允许多个候选方向共存、淘汰、保留 Explore 或发展 Branch；随证据与 Human 意图逐渐形成 Anchor、Provisional Mainline 和科学目标。Human 决定核心方向，规划围绕待获得的认知及证据，而非预制任务流水线。

默认渐进建立 Workspace，也支持 Human 选择更早或更晚。获得对应实施授权后，用真实已知/未知内容建立最小 `RESEARCH.md`、thin `AGENTS.md`，通常另有简洁 `README.md`、`.gitignore`；不覆盖已有指令，不预建空目录，不为模板填造方法与结果。科学讨论、早期调查、Workspace 建设和授权研究可以交替，不需等最终科研方案。

分析、公开文献调查、读取可访问材料与提出实验设计可主动开展；项目写入、代码开发、计算实验、GPU/付费 API、正式 Mission 和对外发布分别受操作与资源授权约束。正式实验需有效目标、权限、预算与停止条件；模式切换不扩权、不重置预算。自然进入 Interactive、Delegated 或 Autoresearch，持续执行能力仍依赖实际 Harness。

首次响应直接贡献科学分析，辨别当前意图的关键科学区别、竞争方向与优先讨论问题；成熟方案直接深入，不立即输出完整科研计划或目录。

<a id="s10-6-4"></a>
### 10.6.4 Existing Project Refactoring Entry Document

文件：[entrypoints/adopt-and-refactor-project.md](../../../entrypoints/adopt-and-refactor-project.md)。采用 **Research-aware Assessment + Collaborative Refactoring + Research Continuity**。

先按需理解科学背景、科研资产与执行条件：问题/主线/假设/发现/贡献及缺口；知识、文献、外部仓库、代码、配置、实验、图表和论文；环境、命令、活跃工作、指令、Git 和恢复条件。采用渐进读取，不要求初始全量审计。区分事实、Human 已确认意图、推断、矛盾与未知，不凭代码补造设计原因或历史叙事。

主动识别已有优点、科学与工程问题及改善价值，可质疑 Research Question、方法和证据，但不因“重构”默认否定成熟研究。区分：

| 意图 | 默认语义 |
|---|---|
| Adoption | 整合科研入口、约定与连续性，保留科研方案 |
| Refactoring | 改善组织和工程，保留科学及评价语义 |
| Research Redesign | 重新考虑问题、假设、方法或验证，重要改变另有相应确认与执行授权 |

科研审视深度与目录重构程度独立。默认 Non-invasive Adoption；Incremental Refactoring 在局部授权内自主；Full Restructuring 需 Human 明确确认及实施授权或适用明确预授权。支持聚焦、跨组件或全面范围，深入讨论不等于允许全量迁移。

保护 dirty/untracked、本地及外部仓库实际修改、数据、原始证据、评价协议、重要知识和历史、Checkpoint、活跃运行、累计及在途预算。保持 Track、Milestone、Mission、Run 稳定身份和链接，变更前有与风险相称的可恢复基准、验证与回退方式。不得 reset/clean/覆盖无关修改，不因重构擅自终止或重复运行实验。

目录移动、抽取共享函数需要路径及行为检查；数据加载、预处理、种子、指标、Baseline、算法改变可能影响科学语义。明确工程与科学改变，保留相关版本与证据，按实际影响获得授权并重验。执行成功不等于科学等价。

不为新格式回填未知配置或 Provenance，不要求整理全部历史实验。Kit 是参考，已有合理结构/命令/依赖优先复用；不把符合推荐目录当成目标。首次响应给出科学理解、资产概况、优点、问题/机会、未知与首个主题。完成约定改善后自然恢复正常科研。

<a id="s10-6-5"></a>
### 10.6.5 Document Organization & Conversation Continuity

采用 **Self-contained Entry + Context-aware Discovery + Persistent Collaboration**。每份入口内置目的、核心背景、协作和授权、场景分析、资源定位、首轮响应及连续性要求；不依赖历史聊天。核心背景包括 Human-directed / Agent-driven / Autoresearch-capable、thin `AGENTS.md`、rich `RESEARCH.md`、持久共享知识与证据、独立可选 Kit。Conversation Independence 不等于所有执行资源自包含。

三份英文 Markdown 放在 `entrypoints/`，讨论语言适应 Human。每份约 600–1,000 英文词是软参考，重构可略长；适度详细，不复制完整九原则或全部规范。为独立可用保留适量共同内容，不增加 `COMMON_INSTRUCTIONS`、强制附属文档、Loader、Registry、索引或新管理系统。入口不会覆盖或替代项目 `AGENTS.md`。

资源发现优先 Human 路径、当前 workspace、附件、可访问 repository、已有明确配置、入口相对位置；不硬编码机器绝对路径、不广泛扫描。Kit 优化重视相关权威设计；新项目重视科学意图；已有项目重视实际科研和资产。不强制统一必读列表。资源缺失说明已知/未查证边界，继续不依赖缺失资源的有效讨论；真实实验依赖仍须满足。

跨 Session 恢复已有成果：继承已确认决策及理由、开放问题、实际修改/验证、未完成与待实施内容，核查真实文件、运行、授权与资源，再继续。除新证据、矛盾或 Human 要求，不反复重开已定议题；不能默认每次都是新状态，也不假定已确认方案已经实施。

持久化采用既有权威位置：设计认知进相关设计，科学认知进 `RESEARCH.md` / 主题 Notes，重要演进进必要 History，实际验证进 Validation，复杂执行进必要 State。长期未完成讨论确有需要才用可选滚动工作文档，综合更新目标、已确认/开放问题、实施事实与下一重点。保存认知、决策和实际成果，不保存全聊天，不按 Session 堆文件，不默认新增固定状态文件。

入口自身保持通用稳定，不记录某次进度、项目 RQ、具体重构方案、Mission 状态或 Session 摘要。根 README 提供三入口、使用方式和各自短自然提示词（适应 Human 使用语言），位置与初始意图足够即可。初始体验应主动、有内容、可逐步落实，而非需要 Human 再重复说明协作规则。

验证纳入既有 [场景资源](../../validation/validation-scenarios.md#entrypoint-conversations)，覆盖 Fresh Agent、Open-ended、Focused、Proactive、Progressive Confirmation、Implementation Authorization、Missing Resources、Resume 和 Minimal Overhead。静态覆盖与真实新对话效果分别记录；未实际运行的 Fresh Agent / 跨 Session 场景必须标未验证。入口集成时的检查结果与未验证范围见 [入口集成报告](../../validation/entrypoints-integration-report.md)。

## 验收与限制

验证至少包含多项目复用、已有项目接入、不同 Harness 使用、Kit 缺失降级、正式工具依赖恢复和选择性更新。实际验证范围与限制见 [验收记录](../../validation/acceptance-criteria.md) 及其引用的报告；模板、工具或入口存在，不代表这些场景已经通过验证。
