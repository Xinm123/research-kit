# Specification 01 — Human Interface

> 已确认设计整合；`RESEARCH.md` 的信息职责规范，不是本次生成的项目模板。

[整体设计](../DESIGN.md) · [Principles](../PRINCIPLES.md) · [来源 S01](../SOURCES.md#s01)

## 定位与共同约束

`RESEARCH.md` 是 Human 的唯一默认科研阅读入口，也是 Human 与 Agent 共享的 Living Research Brief。它服务于科研理解、进展判断、深入分析和决策，由 Human 与 Agent 共同维护。采用标准 Markdown，允许公式、表格、图表与上下文链接，不依赖特定渲染平台。

顶部 Dashboard 帮助快速概览，正文保留足够深度以理解当前研究。30–60 秒 Quick Overview、3–5 分钟 Research Brief、按需 Deep Dive 是体验目标，不是字数或篇幅限制。内容是否留在主页，取决于其对当前科学理解和决策的价值。

七个模块是逻辑职责，不是必须填写七个空表单。Dashboard、Mainline、Roadmap、Findings & Analysis、Open Questions & Next Steps 构成常规核心；Explore/Branches 和 Resources 按实际内容出现。早期项目可简化标题、合并表达，明确“尚无成熟 Mainline”“尚未验证”，不编造缺失内容。

<a id="s01-1"></a>
## 01.1 Research Dashboard

采用已确认方案 **Research Dashboard + Lightweight Execution Summary**。

| 信息模块 | 内容与存在条件 |
|---|---|
| Project Snapshot | 核心问题、Mainline 成熟度、整体科研状态；核心信息 |
| Executive Summary | 当前最重要科学判断与整体研究理解；核心信息 |
| Stage Progress | 五类科研活动的当前进展；提供全局视角 |
| Recent Highlights | 最近值得 Human 了解的科学发现和重要变化；按需 |
| Current Focus | 当前主要科研目标、关键 Milestone 与关注重点 |
| Attention Required | 重要待决事项、建议、风险或阻塞；按需，无事项不留空壳 |

模块可用自然段、表格或列表合并呈现。Stage Progress 不应把非线性科研压成固定阶段闸门，也不将主观科学成熟度伪装为精确百分比。Dashboard 只概览 Roadmap，不复制全部目标细节。

Recent Highlights 描述科学意义，不记录每次运行、文件修改或 Agent 操作。出现新发现、主线/优先级实质变化、阶段状态变化或待决事项变化时才局部更新，无需每次实验重写整页。

存在活跃 Mission 时，可展示执行模式、Mission、最近已知状态、活跃实验概况、相关预算与 Human 待决事项。注明最近更新时间或 Checkpoint；引用执行记录，不能将静态摘要宣称为实时监控。详细 Job、进程、设备、任务队列等仍属执行层。

Attention Required 可区分待决策、需批准、建议、风险/阻塞；提供背景、选项、Agent 建议、证据和影响范围。只有依赖该决定的活动等待；授权内独立且有价值的研究可继续。完整决策分析按需链接。

<a id="s01-2"></a>
## 01.2 Research Mainline

采用 **Scientific & Technical Mainline**。Mainline 应使读者理解方法是什么、为何这样设计、创新空间和缺少哪些证据，而无需先打开源代码。

| 逻辑信息 | 应回答的问题 |
|---|---|
| Research Question | 希望解决什么问题？ |
| Motivation & Significance | 为什么值得研究？ |
| Research Gap | 现有研究哪里不足？ |
| Working Hypotheses | 当前提出哪些可检验假设，支持程度如何？ |
| Technical Approach | 准备如何解决问题和验证假设？ |
| Scientific Rationale | 方法为什么可能有效，机制解释是否仍是假设？ |
| Emerging Contributions | 可能形成什么新知识，哪些贡献已获证据？ |

七项不要求独立标题。允许关键公式、算法原理、架构图、技术分析及必要实现细节；默认达到科学与技术理解深度，局部可深入，但不复制完整代码和所有技术设计。

Research Anchor 包含相对稳定的问题、目标和边界；Scientific Understanding 与 Research Approach 随证据演进。改变 Anchor 默认由 Human 决定，其他层次仍受已有授权约束。早期允许方法、假设和贡献不完整。

Mainline 表达当前相信什么、采用什么路线；Findings & Analysis 解释为何相信、证据有多充分。对于理解当前路线必不可少的实验结果，允许直接呈现，避免机械拆分。主页保留当前有效主线，重要旧方案及转变原因进入 History/Notes，不累积 Mainline V1、V2、V3 全文。

<a id="s01-3"></a>
## 01.3 Research Roadmap

采用 **Complete Overview + Selective Detail + Rolling-wave Planning**。完整展示项目科学目标全景，充分展开当前关键 Milestone，远期目标保持简洁并逐步细化。

Stage 提供全局科研活动视角；Milestone 是核心目标单位；Sub-milestone 仅在有独立科学意义或关键验证需求时出现；具体操作 Task 留给执行计划。Roadmap 要呈现已取得的实质进展、距离目标的差距、证据、依赖和下一步重点。

完成状态与科研结论分离。可靠否定假设可以完成“检验假设”的目标；跑完预定实验不代表证据充分。不为追求进度降低 Exit Criteria。重要规划变化保留原因、依据和影响。具体状态、权限与存储规则由 [Specification 03](03-research-roadmap.md) 维护。

<a id="s01-4"></a>
## 01.4 Research Findings & Analysis

采用 **Topic-centric, Evidence-grounded, Analysis-rich**。这是科研认知与分析中心，以科学主题和 Finding 组织，不能退化为实验批次或时间顺序列表。

重要发现尽可能形成 Finding → Evidence → Interpretation → Validity & Limitations → Implication 的逻辑：发现了什么、依据是什么、如何解释、存在何种竞争性解释和混杂因素、可靠程度与适用范围如何、对 Mainline 或后续研究意味着什么。这些是分析要求，不是每项必须填齐的字段。

允许定量比较、公式、推导、机制分析、文献综合、失败案例及技术细节。实验证据、理论/方法认识、机制发现、反面结果与条件性结论均有价值。初步结果、充分支持、受到反面证据挑战、混合或不确定等状态应依据实际证据表述，不混用运行状态。

新证据出现时综合已有分析，修订或替换过时判断，保留重要转变与原始证据。简单重要发现可直接在主页完整分析并链接原始记录；复杂、独立或可复用主题才下沉至 Note。不是每个实验都需要独立报告，也不是每项发现都必须同时维护四层文本。

<a id="s01-5"></a>
## 01.5 Exploration & Branches

采用 **Mainline-centric, Branch-aware, Selective Depth**。主页聚焦主线，同时呈现整个重要研究空间。

Explore 可以是目标尚未完全明确的初步方向，通常轻量，不强制 Roadmap、Mission 或独立文件。Branch 有相对独立研究目标、可行验证路径与持续投入价值，可按需拥有研究简报、子 Roadmap 和 Mission。

Explore 简述科学问题、潜在价值与初步判断；重要活跃 Branch 可直接展开技术路线、证据、分析、与 Mainline 的关系及下一步。次要路线采用摘要与链接，不让所有 Branch 具有与主线相同篇幅。可支持替代、互补、机制分析等科研关系，不要求固定分类体系。

成果整合后进入主线相应位置，避免重复；暂缓方向保留恢复价值，终止方向选择性归档并留下重要失败原因；低价值临时 Idea 不必永久保存。Branch 可以按证据演进，但大幅转移资源、改变 Anchor 或 Spin-off 仍遵循授权，不规定固定主线/支线预算比例。

<a id="s01-6"></a>
## 01.6 Open Questions & Next Steps

采用 **Question-driven, Priority-oriented, Decision-aware**，连接当前知识与下一步科研决策。

包含重要 Open Questions、Risks & Uncertainties、Next Research Priorities 与 Human Decisions。解释问题为何关键、目前缺什么证据、接下来为何值得优先投入，按科学价值、信息增益、风险与资源成本综合判断；不要求统一评分算法。

Roadmap 表达整体目标，Next Steps 表达近期科学优先级，Execution Plan 表达如何执行。Human 不需要编写全部 Task；Agent 可在既有授权内将优先事项转为行动或 Mission。但 Research Priority 不等于 Execution Authorization。

采用 Active Questions + Rolling Priorities：解决后将知识整合进 Findings；失效或低价值问题移除或按需归档；当前优先级滚动替换，不形成无限 Backlog。已作出的重要 Human 决策进入权威知识与必要历史；等待中的请求不能写成已经获批。

<a id="s01-7"></a>
## 01.7 Research Resources

采用 **Contextual Links + Curated Resource Index**。在相关分析处链接证据、详细 Note、Track、文献或决策；末尾可精选重要资源入口，帮助按需深入。

覆盖需要时的 History、Notes、Literature、Decisions、Experiments、代码、图表或稿件等重要材料，不维护完整文件清单、每个 Run 或每篇文献索引。优先相对路径，外部资产使用稳定可追溯引用。

`RESEARCH.md` 导航服务于科研理解；`README.md` 导航服务于环境、使用和复现；`AGENTS.md` 导航服务于工作约束与 Agent 获取上下文。资源变化时更新相关链接，无资源则不保留空模块。

## 维护与验收

`RESEARCH.md` 提供当前研究的实质性综合，使 Human 理解问题、方法核心、关键证据、局限与近期优先级。正文保留影响当前理解和决策的必要分析，完整推导、系统比较及详细诊断按需进入主题文档，并在相关位置链接。内容随研究重点更新，避免累积全部研究过程。

原始实验事实由 Run Record 维护；完整主题论证优先在一处维护，简单时可直接位于主页。同一结论可以在专题文档中说明如何成立，在主页中说明对当前研究的意义；引用同一证据，避免两处独立维护完整论证。按实际认知变化修订受影响内容，滚动整合而非无限追加。

例如，新对照表明方法收益主要来自额外计算预算：先更新相关分析及主页中受影响的判断；目标状态、证据缺口或优先级改变时更新 Roadmap；构成重要发现或路线转变时保存必要历史及理由；恢复信息改变时更新 State。一次结果不要求同步更新所有载体，也不能留下已经失效的当前判断。

V0 检查七项信息职责、重复维护与来源边界。未来场景验收须让一段时间未参与的 Human 从主页恢复理解，并能核查关键结论、发现及待决事项。此体验和 Agent 维护效果尚未实测。
