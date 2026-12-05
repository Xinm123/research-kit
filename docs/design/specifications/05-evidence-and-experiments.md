# Specification 05 — Evidence & Experiments

> 已确认设计整合。记录实验事实、评价科学有效性与提出科学主张具有不同职责。

[整体设计](../DESIGN.md) · [来源 S05](../SOURCES.md#s05) · [工具候选](10-research-kit.md#s10-3)

<a id="s05-1"></a>
## 05.1 Research Evidence Architecture

采用 **Evidence-grounded, Claim-traceable, Scientifically Rigorous, Minimal Structure**。逻辑证据链为 Source → Observation → Analysis/Interpretation → Finding → Claim；不要求每个节点成为文件、数据库实体或图节点。

| 层次 | 内容与边界 |
|---|---|
| Source / Raw Evidence | 原始实验、文献、理论推导、代码诊断或机制证据及来源 |
| Observation | 实际观察到的事实，附适用条件 |
| Interpretation / Analysis | 对观察的解释、推理与竞争性解释；可能尚未证实 |
| Finding | 综合证据形成的当前科学认识，允许条件性、不确定或负面结论 |
| Claim | 能够负责任地提出的科学主张；强度不超过证据 |

证据与发现、主张是轻量多对多引用。同一 Run 可支持不同主题，一个 Finding 也可综合多个 Run、文献与理论依据。证据质量依据直接性、控制条件、可靠性、覆盖与局限等科学判断，不引入统一质量评分。

Run Status、Evidence Validity 与 Scientific Outcome 分开：程序执行成功不证明设计有效；有效实验也可能反驳假设。Negative Evidence 与正面证据同等重要，保留失败条件和不确定性，不能只选择有利结果。

默认 Markdown、稳定 ID 与链接；Hypothesis、Finding、Claim 仅在有追溯价值时编号。独立 Claim–Evidence Map 在核心主张或稿件复杂时按需维护，不默认 Evidence Graph、中央数据库或完整实体体系。

<a id="s05-2"></a>
## 05.2 Experiment Design & Planning

采用 **Progressive Experimental Rigor + Adaptive Experimentation + Bounded Autonomy**。Experiment Plan 是科学验证设计，Config 是可执行参数，Run 是一次执行，Experiment Group 是可选分析分组；它们与 Milestone、Mission 分别独立。

| 严谨层次 | 设计重点 |
|---|---|
| 快速探索 | 低成本试探、可行性和诊断，保存必要事实与限制 |
| 结构化研究 | 明确科学问题、对照、变量、可比条件和分析计划 |
| 正式验证 | 在重要验证前明确标准、评价协议、统计可靠性与主张边界 |

计划应能说明希望区分什么假设或解释、实验设置和对照是否足够、有哪些混杂、需什么证据才能判断。复杂组合可以轻量 Experiment Matrix 表达因素、配置、重复与预估成本；不默认独立计划文件或固定全量实验清单。

Agent 在有效授权内自主设计、排序、调整或提前结束实验。依据科学价值、信息增益、成本、风险和已有证据选择后续行动，允许重新规划；不要求固定探索比例、统一评分算法或机械跑完矩阵。

探索性发现与事先定义的正式验证分开，不把事后选出的假设包装为预设验证成功。正式评价标准不能为结果好看而改变。所需资源来自 Mission/项目授权，计划中的实验不自动获批。

<a id="s05-3"></a>
## 05.3 Experiment Execution & Run Records

采用 **Run-centric Records + Unified Summary**。每次独立执行具有唯一 Run ID，不随 Track 角色、Session 或科学结论改变；失败、取消、完成的 ID 不复用。相同 Config 重新独立运行默认新 Run；从 Computational Checkpoint 延续同一逻辑运行时，保留恢复关系、执行分段和真实事实，不能伪装为全新独立重复或覆盖旧失败过程。

单执行者可递增编号，跨机器并发需独立生成唯一标识。最终 ID 生成和重试/恢复的具体工具接口待实现，不将示意 `RUN-001` 视为已经具备并发安全的分配机制。

Run Record 默认轻量 YAML/JSON；以下是逻辑信息范围，不是冻结的软件 Schema：

| 信息组 | 应可恢复的信息 |
|---|---|
| Identity & Context | Run ID、实验目的；按需关联 Track/Mission/Milestone |
| Configuration | 实际 Resolved Config、数据/模型引用、随机种子、评价协议 |
| Provenance | 实际 Git Revision、本地修改、环境引用、命令、相关硬件 |
| Execution | 执行状态、开始/结束时间、退出或中断信息、位置/Job ID、资源消耗 |
| Results & Artifacts | 原始 Metrics、Logs、输出、必要 Checkpoints 及引用 |
| Validation | 证据有效性、限制、失败或失效原因；与执行状态分开 |

具有科学意义的正式实验至少要知道：运行了什么、为何运行、真实条件、产生什么结果、如何定位原始产物。重要实验采用更完整记录。无法获取的配置、资源或版本明确缺失；不能由命令文本猜测并填成“实际已捕获”。

Resolved Config 指默认值、配置文件和命令行覆盖合并后的最终生效参数。仅保存部分启动参数不足以证明完整条件已恢复。Git Commit 之外还须能识别并恢复相关未提交修改；只记 `dirty=true` 可提示风险，但不足以重建正式实验代码。

自动化负责可捕获的 ID、命令、时间、Git、状态、配置/环境事实；科研代码输出 Metrics；Human/Agent 给出科学目的并判断有效性、结论与意义。工具不自动认定公平比较或假设成立。

每个 Run 独立记录与输出，CSV 等结果 Registry 优先自动生成、可重建。更正错误须保留原始事实及必要修正说明，不能随新解释覆写原始指标。运行事实可正常从开始更新到结束；“保护原始事实”不禁止补充实际执行信息。

长程实验与 Agent Session 解耦，保存真实 Job、位置和 Checkpoint；新 Agent 核查已有执行而非盲目重启。无法访问 Runtime 时状态为 Unknown，不由旧 State 或进程未在本机出现推断已停。并行执行必须避免重复 ID、并发覆盖与资源冲突。

<a id="s05-4"></a>
## 05.4 Results, Artifacts & Storage

采用 **Logical Workspace + Configurable Artifact Storage + Value-aware Retention**。默认本地文件系统；科研项目与大型计算产物逻辑分离，不强制物理分离或专用存储服务。

Git 管理知识、代码、配置和轻量记录；大型数据、权重、缓存和 Checkpoint 按需求放在项目内忽略目录、外部目录、共享存储或其他可配置位置。Artifact Identity 与物理路径解耦，Run Record 保存可理解且可访问的引用，迁移时可更新位置映射而不改写科研语义。具体 URI/Manifest 格式未冻结。

Artifact Manifest 默认内嵌 Run Record，产物复杂时才独立。共享数据、模型和外部代码引用真实版本，避免同名覆盖。位置存在不等于内容仍可用，恢复和重要主张验证时核查必要资产。

选择保留考虑科学价值、重新获取/计算成本、复现需求、资源和授权。Checkpoint 可区分 Latest / Best / Milestone / Pinned；这些是保留策略，不要求永久保存所有版本。重要证据或不可替代本地修改须可靠保存/备份。

清理产物不删除 Run Record、科学结论依据或必要保留信息；记录哪些产物已移除及造成何种复现限制。不可逆清理遵循有效授权。跨机器按需访问、同步和备份，不默认复制所有缓存、模型或外部仓库。

<a id="s05-5"></a>
## 05.5 Reproducibility & Evaluation Integrity

质量保障包括 Reproducibility、Experimental Validity、Evaluation Integrity、Fair Comparison、Scientific Integrity。能重复运行不代表科学比较有效。

| 内部复现等级 | 含义与适用方向 |
|---|---|
| Traceable | 知道做了什么、主要条件与结果；快速探索/诊断 |
| Repeatable | 实际代码、完整配置、数据/模型和环境可定位，可在兼容条件下重跑 |
| Reproduction-verified | 已实际重复或独立复现检查，并在明确合理误差内一致；重要证据优先达到 |
| Externally Reproducible（可选） | 面向其他研究者提供代码、环境、数据获取、命令及预期结果等条件 |

这些是本设计的内部词义，不宣称统一学界术语。不强制 bitwise 一致；按科学问题说明复现目标、误差和环境差异。API、数据许可、资产或资源使完整复现受限时明确披露。保存记录不自动升级为 Reproduction-verified；外部发布条件充分也不等于已经外部实测成功。

Evaluation Protocol 是独立、共享、受保护且可版本化的科学资产。重大正式评价变化需对应授权；改变时保留旧版本、说明动机与影响，必要时重跑重要 Baseline。不同协议的结果不能静默混为公平对比。

公平条件依科研问题定义，考虑数据切分、计算/调参预算、模型、输入输出、评价实现和随机性等相关因素。主动防范数据泄漏，区分方法探索与正式验证；统计严谨性与主张强度相配。不规定跨项目统一种子数、显著性阈值或误差。

证据质量检查在重要主张、Mainline 决策、异常结果或评价变化等事件触发。发现错误时保留原始运行事实，标注证据失效/限制，修订受影响 Finding、Milestone、图表与论文，而非为维持结论掩盖错误。机械检查可自动化，科学判断留给 Agent/Human。

<a id="s05-6"></a>
## 05.6 Tables, Figures & Paper Evidence Integration

采用 **Evidence-driven Outputs + Programmatic Generation + Bidirectional Research Integration**。实验 → 分析 → 图表 → 论文是证据来源关系，不是只允许单向或线性科研。

区分 Exploratory、Analytical、Publication 图表的用途和严谨程度。数据型图表优先由代码从 Run Records/Metrics 生成，公开选择、排除和聚合逻辑；重要正式图表可追溯到分析代码、输入数据、Run 和实际条件，并可重新生成。概念图不强制伪造 Run 来源，但须与科学理解一致。

原始记录是事实来源，图表与 CSV 是派生视图；不手动维护多套相互漂移的数字。不只展示有利实验，说明异常、缺失和不利结果；统计方式、公平性和主张范围需要科学判断。

Paper 是科学论证与表达视图，使用同一知识和证据。写作可先于实验全部结束，并反向揭示证据缺口、机制问题或新实验需求。核心 Claim–Evidence Map 按需维护，结果变化时局部更新受影响分析、图表和主张。

Living Research 持续演进；投稿/发布等重要节点可按需冻结 Research Release 的代码、配置、证据和产物版本。冻结不代表获得对外发布权限。默认简单脚本和现有工具，不开发复杂构建 Pipeline 或依赖图系统。

## 验收与尚未验证项

未来需验证：失败/中断和缺失字段可见、唯一 ID、原始记录保护、汇总可重建、实际配置和代码可恢复、评价版本可区分、核心主张可追溯和复现。具体 Schema、记录工具、硬件/资源采集、存储清理与图表生成机制均未在 I01 实现或测试。
