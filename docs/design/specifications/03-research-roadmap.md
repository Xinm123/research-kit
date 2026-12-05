# Specification 03 — Research Roadmap

> 已确认设计整合。Roadmap 规定值得解决的科学问题；执行权限来自有效授权。

[整体设计](../DESIGN.md) · [来源 S03](../SOURCES.md#s03) · [Mission](07-autoresearch-and-hitl.md#s07-1)

<a id="s03-1"></a>
## 03.1 Planning Architecture

采用 **Outcome-oriented, Adaptive & Mission-decoupled Planning**。逻辑关系为 Anchor → Roadmap → Priorities → Mission → Execution，新证据持续反馈各层；不是要求固定执行顺序。

Roadmap 面向科学目标和证据缺口，不是 Task 清单，也不预设必须得到正面答案。复杂验证可按需形成 Research/Experiment Plan；具体实现和操作安排由 Agent 产生。

Milestone 与 Mission 多对多、生命周期独立：一个目标可能经多个 Mission 完成，一个 Mission 也可跨多个目标、Track 或科研活动。Roadmap 目标不提供额外计算、资金或操作授权。

采用 Rolling-wave Planning，近期关键目标具体、远期保持弹性；Conditional Planning 依据支持、反驳或不确定结果决定后续研究。Core / Supporting / Optional 可按需区分目标重要性，不要求每项分类。论文完成度与科学目标关联，但写完章节不等于主张已获证据。

<a id="s03-2"></a>
## 03.2 Milestone & Status Specification

Milestone 是具有独立科研价值的目标。最小逻辑信息是稳定 ID 与标题/Objective、当前推进状态、Exit Criteria；远期标准可先粗略。推进后说明 Current Progress，未完成说明 Remaining Gap，有证据后补充 Scientific Outcome 与 Evidence。Dependencies、Sub-milestones、Priority、Related Tracks、Target Date 按需。

推荐 `M01`、`M01.1`；排序、优先级、Track 归属或实验策略变化不改 ID。实质替换科学目标时建新 ID 并记录替代关系；旧 ID 不复用。逻辑信息不等于要求十三字段表，简单目标可用一行表达。

**推进状态**使用以下七种轻量词汇，允许回退，没有强制线性状态机：

| Progress Status | 判定 |
|---|---|
| Planned | 已纳入规划，尚未正式推进 |
| In Progress | 正开展研究或积累证据 |
| Under Validation | 已有初步结果，正验证可靠性 |
| Achieved | 已满足预先定义的科学完成条件 |
| Blocked | 关键前置条件、资源或授权阻塞 |
| Deferred | 主动暂缓，未来可能恢复 |
| Superseded | 已被新的科研目标替代 |

推进状态与两类科学信息分离：Scientific Outcome 可表达 Supported / Contradicted / Inconclusive / Mixed；Evidence Maturity 可表达 Untested / Preliminary / Supported by substantial evidence / Well-established。这是语义区分，不要求每项 Milestone 固定维护三套字段，也不引入统一证据评分。

Exit Criteria 应定义足以判断问题的证据和有效性要求，例如可信且可复现 Baseline、排除重要混杂、区分竞争性机制或明确泛化边界；不能只写“跑完十个实验”。量化阈值、统计方法和误差范围按科学问题制定，不能事后为完成而降低。

Investigation Success 与 Method Success 分开：可靠反驳假设可使检验目标 Achieved；预算耗尽而证据不足则停止相应执行并标明未解决，可能 Blocked 或 Deferred。后续数据泄漏、评价错误或重要反证可重新打开 Achieved。

允许客观执行指标，如完成实验数、验证数据集数或预算用量；不能把 8/10 次实验当作科学问题解决了 80%。Mission 结束、Run 结束和 Milestone 达成分别判断。

<a id="s03-3"></a>
## 03.3 Roadmap Evolution & Decision Authority

Anchor 相对稳定；Mainline 随科学理解演进；Roadmap 更灵活地调整目标、依赖和顺序。授权边界如下：

| 调整级别 | 默认处理 |
|---|---|
| Routine Adaptation | 局部顺序、拆分和近期策略；授权内 Act directly |
| Scientific Replanning | 证据触发的重要科学规划、路线或目标组织变化；授权内 Act and report，保留依据 |
| Strategic Replanning | 改变 Anchor、重要承诺或超出现有权限；Propose and confirm，或依据明确预授权 |

Human 可直接编辑规划，Agent 应识别最新有效变化并评估影响，不能将每处编辑机械解释为额外资源授权。变化涉及活跃 Mission 时，仅重评受影响目标、约束与 Job，必要时安全调整；无关授权工作可继续。

重要调整至少可恢复变更内容、触发证据、理由、授权依据和影响。可以写入相关 Note/History，无需独立 Roadmap Change Log。科学标准受到保护，禁止为保持进度、正面结果或指标而降低 Exit Criteria；合理修订需说明原因和后果。

<a id="s03-4"></a>
## 03.4 Roadmap Documents & Maintenance

默认内嵌 `RESEARCH.md`，同时承担 Human 概览与权威规划。目标复杂、需要独立维护或篇幅影响阅读时，可独立为 `research/ROADMAP.md`；复杂 Branch 可按需维护子 Roadmap。路径是推荐，可尊重 Existing Project。

每个 Milestone 只有一个权威定义位置，稳定 ID 连接主页概览、Track、Mission 与证据。独立 Roadmap 后，主页保留完整目标全景、当前关键细节和链接，避免两份完整计划；子 Roadmap 与项目规划以引用协调，不重复维护同一目标。

滚动整理当前有效路线：已完成目标保留成果和证据，压缩操作规划；被替代目标保留重要演进依据，移出当前重点；远期目标随证据逐步细化。过去所有计划版本不无限累积，必要工程历史可由 Git 提供，科学理由仍显式保存。

允许重新合并简化。Handoff 引用当前 Roadmap，不复制到 State；State 只保存当前执行焦点与必要关联。默认普通 Markdown、ID 与链接，不引入专用规划数据库或管理器。

## 验收与限制

V0 检查每项重要目标是否有可理解的证据完成标准、权威位置与授权边界。未来应验证：反面结论仍能完成调查目标；旧完成判断可因新证据回退；规划调整不会静默扩大授权、重置预算或破坏活跃实验。未规定适用于所有项目的科学进度百分比、统一阈值或自动判断算法。
