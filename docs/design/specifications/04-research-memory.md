# Specification 04 — Research Memory & History

> 已确认设计整合。Growing Knowledge, Bounded Context。

[整体设计](../DESIGN.md) · [来源 S04](../SOURCES.md#s04) · [Evidence](05-evidence-and-experiments.md) · [State](08-handoff-and-resume.md#s08-2)

<a id="s04-1"></a>
## 04.1 Research Memory Architecture

采用 **Topic-centric, Curated & Progressively Retrievable Research Memory**。科研记忆保存可供未来理解与复用的科学认知，而不是聊天、Session Summary 或全部操作的副本。

| 信息层 | 载体与生命周期 |
|---|---|
| Current Understanding | `RESEARCH.md`；持续修订、替换失效内容 |
| Scientific Knowledge | Research Notes、Literature Notes；按主题深化、合并与关联 |
| Research Evolution | `research/HISTORY.md` 与必要决策依据；选择记录、整理压缩 |
| Original Evidence | 文献、代码、配置、Run、结果与产物；独立保留可追溯事实 |
| Working / Execution Context | `.agent/STATE.md` 及临时工作信息；按恢复价值保留，可覆盖和清理 |

优先更新已有主题知识，仅在有独立科学价值、内容深度、复用或维护需求时创建文档。不为 Idea、Hypothesis、Finding、Claim 各建复杂实体管理体系，不要求每次 Session 形成新报告。

Agent 按问题从主页、相关 Note 和链接进入原始材料，普通文件搜索与上下文引用优先。默认不引入 RAG、向量数据库、Knowledge Graph、Memory Service 或独立 Memory Agent。

<a id="s04-2"></a>
## 04.2 Research Notes & Knowledge Organization

**One Coherent Topic per Note**。Note 围绕完整、相对独立的科学主题，可从初步思考逐渐形成成熟分析；不以一次实验、一个微小观察或单次对话作为默认粒度。

可包含 Idea & Concept、Literature Synthesis、Method Design、Experimental Analysis、Mechanism Investigation、Failure Analysis 等内容。这些是知识用途，不是必须建立的目录分类或模板族。

推荐表达主题/问题、当前理解、证据与分析、竞争性解释和局限、结论或下一步；视需要使用完整技术讨论、公式、图表与推导。结构是参考，不强制固定字段和篇幅。

默认扁平组织于 `research/notes/`，使用语义化 kebab-case 文件名。Note ID、Frontmatter、专门分类和独立 Knowledge Index 都按实际价值引入。相关主题多到检索困难时才增加精选导航，不维护全量重复索引。

单篇 Literature Note 侧重来源自身的内容、方法与局限；Research Note 综合多篇文献、理论或实验回答本项目问题。文献来源与项目科学推断要区分。知识默认项目共享，Track 特有深入分析可按需就近组织并链接。

Note 可拆分、合并、重写和反向整合，维护必要引用。新证据出现时更新当前科学判断；有历史价值的旧判断及触发原因进入历史/决策依据，原始证据不随正文重写而丢失。

<a id="s04-3"></a>
## 04.3 Research History & Decision Records

`HISTORY.md` 是 **Curated Research Evolution Timeline**：解释为什么研究走到今天，区分 Research History、Decision Rationale 与 Engineering History。Git 记录文件变化，不能替代科学选择理由。

记录确立 Research Anchor、发现重要 Gap、形成或替换 Mainline、核心假设被证伪、重要发现、Branch 整合/终止、Human 战略决策、重要 Milestone 等事件。普通代码修改、常规读论文、普通 Run、Session 结束或仅更换机器不自动进入 History；若环境变化导致结论失效，记录的是科学影响。

采用 **Research Epochs + Recent Events**。Epoch 是具有相对一致科学认识、目标或主技术路线的研究时期，不是固定五阶段；不必预定义，也不随每次小调整新建。当前近期重要事件可保留较细粒度，结束时期综合成可理解的演进总结，保留失败原因、结论边界和证据链接。

History 可以编辑、合并和归档，不是 append-only 文件。整理要保留当时知识条件，不能以今日结论重写当时理由，也不能把已被推翻的旧假设留作当前知识。近期事件可压缩为时期总结，详细分析和原始事实按需追溯。

重要决策应可回答：Context、Trigger、Alternatives、Decision、Rationale、Evidence、Authority、Implications、Revisit Conditions。它们是逻辑信息，不要求九字段表。

| 情况 | 默认保存方式 |
|---|---|
| 常规执行选择 | 不额外记录；可由 Git/Run 等恢复 |
| 简单重要科学判断 | 相关 Note 内保存 |
| 重要路线变化 | History 摘要 + 详细分析引用 |
| 复杂重要决策 | 按需独立 Decision Record |
| Human 战略决策 | 保存实际决定、授权与必要理由，不必保存完整聊天 |
| 等待中的请求 | 留在当前决策请求/State，不写成已完成决策 |

Act and report 保存重要自主判断及权限依据；Propose and confirm 保存 Human 实际确认，不将推荐选项或沉默视作批准。后续可重新评价旧决策，但当时事实与真实理由保留。路径推荐 `research/decisions/`，不默认要求每次 Mainline 变化新建 Dxx 文件。

<a id="s04-4"></a>
## 04.4 Memory Lifecycle, Compaction & Retrieval

逻辑操作包括捕获、判断、整合、整理、归档和复用，不是每次活动都执行的六步流程。维护自然嵌入科研，不构造独立管理工作流。

三种节奏分离：原始证据尽可能连续自动捕获；科学综合由实质认知变化触发；文档整理局部优先、按实际阅读与维护需要进行。普通实验完成不必同步重写主页、Note、History 和 State。

持久化依据是长期科学价值、后续决策、避免重复探索和恢复成本；不保存所有临时想法或推理。重要失败条件、不确定性、反面结果与决策理由都可能具有长期价值。

Rolling Compaction 采用综合、去重、抽象与归档：同主题零散认识合为当前分析；重复表达合并；结束时期抽象为科学演进总结；非当前重点材料从必要阅读路径移出。核心文件不随项目时间线性累积全部过程。

压缩保护边界包括：重要原始证据、负面结果、适用条件、不确定性、历史决策真实性、授权及必要资源事实。不能将“为了精简”当作不可逆删除重要证据的理由。知识集合可增长，不设置统一硬性字数、行数、归档周期或 Token 阈值。

渐进检索由科研意图驱动：先理解当前问题和相关索引/摘要，再读必要主题分析、Track、实验或历史；不同任务加载不同上下文。重要科学判断、正式主张或恢复操作前核查相关来源是否有效；不要求每次小任务全项目审计。

## 验收与限制

未来应在多轮科研中验证：当前知识是否被有效综合；History 是否仍可读；关键失败与决策依据是否可恢复；新 Agent 是否减少重复分析与实验。单看文件数量或长度不能证明记忆质量。压缩策略、检索效率与长期维护效果尚未通过真实科研验证，辅助脚本仅在出现实质瓶颈时考虑。
