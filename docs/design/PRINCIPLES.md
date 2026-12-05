# Research Workspace — Principles

> 九条已确认原则的完整整合。稳定 ID 为 P01–P09。名称统一采用后期 Architecture Acceptance 的表达；早期名称别名见 [整理决策](CONSOLIDATION.md)。原则是架构依据和验收标准，不是要求逐条复制到 `AGENTS.md` 的九条指令。

[整体设计](DESIGN.md) · [来源](SOURCES.md) · [覆盖矩阵](COVERAGE.md)

<a id="p01"></a>
## P01 — Human-directed, Agent-driven, Autoresearch-capable

Human 保有核心科研方向与重大决策权，Agent 在所有层级均可主动提议、质疑、探索、分析。Agent 应成为科研活动主体，能围绕目标自主形成研究策略，而非仅执行 Human 给出的完整任务清单。

默认 Flexible Mainline：Research Anchor 相对稳定，假设、方法与验证路线可在授权内随证据演进。替代路线可先成为 Provisional Mainline，经充分验证后提升；只要不改变 Anchor、不突破授权且依据充分，不要求另行审批每次科学路线调整。重要调整保留触发证据、选择理由、局限与影响，并向 Human 汇报。

支持 Interactive、Delegated 与长程 Autoresearch。Human 可随时讨论、指导、调整授权或停止；等待决策时默认只阻塞依赖该决策的活动。自主程度变化不产生额外权限。

验收关注：Agent 能否自主回答科研问题、适应负面证据、尊重授权和停止条件；持续运行本身须由实际 Runtime 支持。落实于 [02](specifications/02-mainline-and-branches.md)、[03](specifications/03-research-roadmap.md)、[07](specifications/07-autoresearch-and-hitl.md)。

<a id="p02"></a>
## P02 — Human-first Research Interface

Human 的唯一默认科研阅读入口是 `RESEARCH.md`。顶部 Summary-first，正文 Analysis-rich，形成 Dashboard + Living Research Brief。Human 应可快速了解项目，并直接进入对科学问题、技术方案、证据与局限的深入讨论。

主页包含 Mainline、Roadmap、Findings & Analysis 等七个逻辑模块，允许公式、方法架构、图表、机制推导、竞争性解释和必要实现细节。不能为了短小将科研分析全部移出主页，使其只剩状态或链接。更深材料通过上下文链接渐进呈现。

30–60 秒概览、3–5 分钟理解当前科研、按需深入是体验目标，均非强制字数或时间门槛。早期内容可以不成熟，不填造尚不存在的方法和贡献。

验收关注：Human 离开一段时间后，能否从一个入口理解研究及关键决策，而无需先读代码、完整日志或聊天历史。落实于 [01](specifications/01-human-interface.md)。

<a id="p03"></a>
## P03 — Separate Interfaces, Shared Knowledge

Human 和 Agent 的工作入口分别是 `RESEARCH.md` 与 thin `AGENTS.md`，但两者共享同一套科研知识、证据、Roadmap 和必要执行状态。入口不同不意味着维护两套科研事实或独立 Agent 科研知识库。

`AGENTS.md` 是 Minimal Operating Contract + Workspace Map，仅提炼必要行为规则、权限与稳定导航。完整九条原则保存在设计规范；不要求保留 P01–P09 编号或一一对应，也不通过十几份强制必读附属规则制造表面上的 Thin。

允许原始记录、综合分析、主页摘要和论文等多种表达视图；同一实验保持唯一原始事实来源，摘要用引用和综合表达连接。Interactive 与 Autoresearch 不需要知识导入或同步系统。

验收关注：任何协作模式产生的重要认知都可直接被另一模式使用，且不重复维护事实。落实于 [01](specifications/01-human-interface.md)、[05](specifications/05-evidence-and-experiments.md)、[06](specifications/06-agent-interface.md)。

<a id="p04"></a>
## P04 — Adaptive Mainline

科研以稳定问题为锚点，以证据而非对初始方案的忠诚决定路径。早期允许没有 Mainline；后续可以从探索进入暂定或确立的主线，也可在反面证据出现时重新审视已有主线。

支持主线外的轻量 Explore 与持续 Branch。Branch 可以贡献局部成果、提升为 Mainline、暂停、终止、归档或重新激活；发展为独立项目默认需 Human 确认。Track 身份不随角色、成熟度、活动状态或执行 Session 改变。

科研进度按问题是否得到充分回答评价。可靠证伪也可能完成验证目标；实验跑完、Mission 结束或指标提高不直接代表科研目标达成。重要主线和规划调整可追溯。

验收关注：新证据能否改变当前科学判断和 Roadmap，同时保持 Anchor、历史和授权连续。落实于 [02](specifications/02-mainline-and-branches.md)、[03](specifications/03-research-roadmap.md)。

<a id="p05"></a>
## P05 — Curated Research Memory

选择性保存具有长期科研价值的知识、证据、分析、失败经验和决策依据。知识按完整主题积累，优先综合和修订已有内容，避免按日期、Session 或每个微小对象制造碎片文件。

采用 Bounded Documents, Growing Knowledge。`RESEARCH.md` 是当前认知的 Living Document；`HISTORY.md` 是经过编辑的科研演进史，均不无限 append。历史可采用 Research Epochs + Recent Events，结束时期的零散事件可合并为保留原因和证据链接的综合总结。

Rolling Compaction 压缩重复表达和必要阅读成本，不压缩或抹去原始证据。当前认知、历史理由与原始事实分离；详细知识允许持续深化，Working State 允许覆盖和清理。重要授权及累计预算不可随临时状态清理而消失。

验收关注：多轮研究和多次主线变化后，新 Agent 仍能定位当前知识与重要失败原因，而不必阅读全部历史。落实于 [04](specifications/04-research-memory.md)、[08](specifications/08-handoff-and-resume.md)。

<a id="p06"></a>
## P06 — Evidence & Reproducibility

重要科研结论必须有可靠、可追溯的依据。区分原始 Source、Observation、Interpretation/Analysis、Finding 与 Claim；不将合理解释当成已经验证的科学事实，不将运行成功等同于假设成立。

采用轻量稳定 ID、链接与必要 Provenance。机械性实验事实尽可能自动记录，科学解释由 Agent 与 Human 完成。保存实际生效配置、实际代码及修改、数据/模型版本、评价协议、结果和产物引用，缺失信息明确披露。负面结果与限制是一等科研资产。

复现严谨程度与科学主张匹配。Traceable、Repeatable、Reproduction-verified 和可选 Externally Reproducible 是不同内部等级；有记录不等于已验证复现。保护正式评价、公平比较、统计可靠性与数据隔离；图表、论文主张可沿证据链追溯。

验收关注：能否从核心科学主张定位分析、Run 及真实条件，并说明证据限制和实际复现状况。落实于 [05](specifications/05-evidence-and-experiments.md)。

<a id="p07"></a>
## P07 — Minimal Overhead

科研优先，维护仅服务于知识质量、证据可靠性和恢复需求。最小项目可从两个核心入口开始，实际新项目推荐四文件；其他目录与资源 Just-in-time 创建，不为形式完整性生成空结构。

原始证据尽可能连续自动保存，科学综合由有意义事件触发，文档按需局部整理。这三种节奏不必相同。不要求每个实验写 Markdown 报告、每轮 Autoresearch 写迭代日志、每个 Session 写 Summary 或 Handoff。

允许必要结构增加，也允许合并、收缩和简化。自动化机械操作，复用 Git、文件系统与已有工具；不提前建设中央管理平台或复杂工作流。最小开销也不意味着禁止具有真实科研价值的重构。

验收关注：一次普通科研活动仅更新真正受到影响的资产；维护成本应低且与项目复杂度相称。落实于 [04](specifications/04-research-memory.md)、[06](specifications/06-agent-interface.md)、[09](specifications/09-project-structure.md)、[10](specifications/10-research-kit.md)。

<a id="p08"></a>
## P08 — Extensible, Portable & Agent-agnostic

核心科研语义不绑定 Agent、模型、Harness、机器或工具链。优先开放可读格式、相对链接、可恢复版本与薄适配；能力随实际需求渐进扩展，而不是要求研究适应固定结构。

Research Kit 是独立、共享、可选的资源集合。项目知识和状态留在项目内；Kit 缺失时基础科研理解、讨论和可用证据分析仍能继续。正式实验确实依赖 Kit 工具时，则须恢复对应实际版本，不能把可选 Kit 误解为科学依赖可以忽略。

Skills 与工具、脚本、参考资料一样只是可选资源，无特殊架构地位，不要求覆盖五阶段，也无最低自定义 Skill 数。Existing Projects 默认非侵入式接入，尊重合理结构和工具链，支持授权内渐进改造与明确授权全面重构。

验收关注：更换 Harness 或移除 Kit 后是否保有完整科研语义；执行能力差异应明确，Research Portability 不等于 Runtime Equivalence。落实于 [08](specifications/08-handoff-and-resume.md)、[09](specifications/09-project-structure.md)、[10](specifications/10-research-kit.md)。

<a id="p09"></a>
## P09 — Persistent & Resumable Research

科研连续性建立在可访问的持久化 Workspace、必要科研资产与可用运行条件上，不依赖原 Agent 内部 Memory 或完整聊天。原生 Session Resume 可使用，但 Workspace Resume 是基础目标。

支持跨 Session、Agent、Harness、机器与执行环境恢复，涵盖 Scientific、Decision、Execution、Computational、Environment 五种连续性。恢复不仅知道下一条命令，还须理解为何研究、当前证据及授权是否仍有效。

恢复采用 Read → Verify → Reconcile → Reassess → Continue。核实活跃 Job、实际代码、产物、环境、Owner 和累计预算，优先接管已有实验，区分有意复现与无意重复。状态未知时明确 Unknown；不能因本地无进程而判断远程任务已停止。

不要求零损失恢复，也不依赖退出前生成完整 Handoff。部分资产缺失可导致局部受限，仍应继续独立、有价值且已授权的研究。文档无法独自保证自动恢复、持续运行、互斥或资源强制控制。

验收关注：无原对话的新 Agent 能否在另一环境中恢复科研理解、核实事实并在原授权内合理继续。落实于 [07](specifications/07-autoresearch-and-hitl.md)、[08](specifications/08-handoff-and-resume.md)、[11](specifications/11-integration-and-validation.md)。
