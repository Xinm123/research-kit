# Design Coverage

> 本次 I01 的文档覆盖检查；“覆盖”只说明在整合文本中已有明确职责，不代表组件、场景或真实科研验证通过。

[整体设计](DESIGN.md) · [来源索引](SOURCES.md) · [审查结果](REVIEW.md)

## 九条 Principles

| Principle | 主要落地规范 | 文档检查 |
|---|---|---|
| [P01](PRINCIPLES.md#p01) Human-directed / Agent-driven | 02、03、07、11；分层权限、证据演进、非阻塞 HITL | 已覆盖 |
| [P02](PRINCIPLES.md#p02) Human-first Interface | 01；七模块、Summary-first / Analysis-rich | 已覆盖 |
| [P03](PRINCIPLES.md#p03) Separate Interfaces / Shared Knowledge | 01、05、06、07；原始事实唯一、共享知识、多阅读视图 | 已覆盖 |
| [P04](PRINCIPLES.md#p04) Adaptive Mainline | 02、03、07；Track 演进、证据完成标准、授权 | 已覆盖 |
| [P05](PRINCIPLES.md#p05) Curated Memory | 01、04、08；主题知识、History、Rolling State | 已覆盖 |
| [P06](PRINCIPLES.md#p06) Evidence / Reproducibility | 05、10、11；实际条件、负面结果、评价保护、复现等级 | 已覆盖 |
| [P07](PRINCIPLES.md#p07) Minimal Overhead | 04、06、09、10；最小结构、局部维护、可逆扩展 | 已覆盖 |
| [P08](PRINCIPLES.md#p08) Extensible / Portable / Agent-agnostic | 06、08、09、10；薄适配、存量项目、独立可选 Kit | 已覆盖 |
| [P09](PRINCIPLES.md#p09) Persistent / Resumable | 07、08、11；五类连续性、事实核查、预算与 Owner | 已覆盖 |

## 11 项 Specifications / 55 个子项

子项计数为 `7 + 4 + 4 + 4 + 6 + 4 + 6 + 5 + 5 + 5 + 5 = 55`。对应同号章节保留确认后的语义；后续修订已就地合并，不重复保留旧方案为平行规范。

| 子项 | 主题与权威位置 | 覆盖状态 |
|---|---|---|
| 01.1 | [Research Dashboard](specifications/01-human-interface.md#s01-1) | 已整合 |
| 01.2 | [Research Mainline](specifications/01-human-interface.md#s01-2) | 已整合 |
| 01.3 | [Research Roadmap](specifications/01-human-interface.md#s01-3) | 已整合 |
| 01.4 | [Research Findings & Analysis](specifications/01-human-interface.md#s01-4) | 已整合 |
| 01.5 | [Exploration & Branches](specifications/01-human-interface.md#s01-5) | 已整合 |
| 01.6 | [Open Questions & Next Steps](specifications/01-human-interface.md#s01-6) | 已整合 |
| 01.7 | [Research Resources](specifications/01-human-interface.md#s01-7) | 已整合 |
| 02.1 | [Research Track Organization](specifications/02-mainline-and-branches.md#s02-1) | 已整合 |
| 02.2 | [Research Track Lifecycle](specifications/02-mainline-and-branches.md#s02-2) | 已整合 |
| 02.3 | [Track Documents & Storage](specifications/02-mainline-and-branches.md#s02-3) | 已整合 |
| 02.4 | [Shared Resources & Execution Isolation](specifications/02-mainline-and-branches.md#s02-4) | 已整合 |
| 03.1 | [Planning Architecture](specifications/03-research-roadmap.md#s03-1) | 已整合 |
| 03.2 | [Milestone & Status Specification](specifications/03-research-roadmap.md#s03-2) | 已整合 |
| 03.3 | [Roadmap Evolution & Decision Authority](specifications/03-research-roadmap.md#s03-3) | 已整合 |
| 03.4 | [Roadmap Documents & Maintenance](specifications/03-research-roadmap.md#s03-4) | 已整合 |
| 04.1 | [Research Memory Architecture](specifications/04-research-memory.md#s04-1) | 已整合 |
| 04.2 | [Research Notes & Knowledge Organization](specifications/04-research-memory.md#s04-2) | 已整合 |
| 04.3 | [Research History & Decision Records](specifications/04-research-memory.md#s04-3) | 已整合 |
| 04.4 | [Memory Lifecycle, Compaction & Retrieval](specifications/04-research-memory.md#s04-4) | 已整合 |
| 05.1 | [Research Evidence Architecture](specifications/05-evidence-and-experiments.md#s05-1) | 已整合 |
| 05.2 | [Experiment Design & Planning](specifications/05-evidence-and-experiments.md#s05-2) | 已整合 |
| 05.3 | [Experiment Execution & Run Records](specifications/05-evidence-and-experiments.md#s05-3) | 已整合 |
| 05.4 | [Results, Artifacts & Storage](specifications/05-evidence-and-experiments.md#s05-4) | 已整合 |
| 05.5 | [Reproducibility & Evaluation Integrity](specifications/05-evidence-and-experiments.md#s05-5) | 已整合 |
| 05.6 | [Tables, Figures & Paper Evidence Integration](specifications/05-evidence-and-experiments.md#s05-6) | 已整合 |
| 06.1 | [Agent Interface Architecture](specifications/06-agent-interface.md#s06-1) | 已整合 |
| 06.2 | [AGENTS.md Content & Operating Contract](specifications/06-agent-interface.md#s06-2) | 已整合 |
| 06.3 | [Context Loading & Capability Selection](specifications/06-agent-interface.md#s06-3) | 已整合 |
| 06.4 | [Agent Working Protocol & Maintenance](specifications/06-agent-interface.md#s06-4) | 已整合 |
| 07.1 | [Research Mission & Authorization](specifications/07-autoresearch-and-hitl.md#s07-1) | 已整合 |
| 07.2 | [Autoresearch Loop & Adaptive Planning](specifications/07-autoresearch-and-hitl.md#s07-2) | 已整合 |
| 07.3 | [Resource Budget & Stop Conditions](specifications/07-autoresearch-and-hitl.md#s07-3) | 已整合 |
| 07.4 | [Human-in-the-loop & Dynamic Intervention](specifications/07-autoresearch-and-hitl.md#s07-4) | 已整合 |
| 07.5 | [Mission Lifecycle & Checkpoints](specifications/07-autoresearch-and-hitl.md#s07-5) | 已整合 |
| 07.6 | [Autoresearch Runtime & Execution Architecture](specifications/07-autoresearch-and-hitl.md#s07-6) | 已整合 |
| 08.1 | [Research Continuity & Handoff Architecture](specifications/08-handoff-and-resume.md#s08-1) | 已整合 |
| 08.2 | [STATE.md & Minimal Recovery Context](specifications/08-handoff-and-resume.md#s08-2) | 已整合 |
| 08.3 | [Cross-session & Cross-agent Resume](specifications/08-handoff-and-resume.md#s08-3) | 已整合 |
| 08.4 | [Cross-machine & Cross-environment Migration](specifications/08-handoff-and-resume.md#s08-4) | 已整合 |
| 08.5 | [Execution Ownership & Handoff Validation](specifications/08-handoff-and-resume.md#s08-5) | 已整合 |
| 09.1 | [Minimal Project Structure](specifications/09-project-structure.md#s09-1) | 已整合 |
| 09.2 | [Standard Project Structure](specifications/09-project-structure.md#s09-2) | 已整合 |
| 09.3 | [Progressive Expansion & Optional Components](specifications/09-project-structure.md#s09-3) | 已整合 |
| 09.4 | [File Naming, IDs & Conventions](specifications/09-project-structure.md#s09-4) | 已整合 |
| 09.5 | [Project Initialization & Existing Project Adoption](specifications/09-project-structure.md#s09-5) | 已整合 |
| 10.1 | [Research Kit Architecture & Responsibility](specifications/10-research-kit.md#s10-1) | 已整合 |
| 10.2 | [Research Conventions & Reusable Templates](specifications/10-research-kit.md#s10-2) | 已整合 |
| 10.3 | [Research Tools, Scripts & CLI](specifications/10-research-kit.md#s10-3) | 已整合 |
| 10.4 | [Reference Resources & Optional Skills](specifications/10-research-kit.md#s10-4) | 已整合 |
| 10.5 | [Kit Organization, Integration & Evolution](specifications/10-research-kit.md#s10-5) | 已整合 |
| 11.1 | [End-to-end Research Lifecycle](specifications/11-integration-and-validation.md#s11-1) | 已整合 |
| 11.2 | [Interactive & Autoresearch Scenarios](specifications/11-integration-and-validation.md#s11-2) | 已整合 |
| 11.3 | [Continuity & Portability Validation](specifications/11-integration-and-validation.md#s11-3) | 已整合 |
| 11.4 | [Architecture Acceptance Criteria](specifications/11-integration-and-validation.md#s11-4) | 已整合 |
| 11.5 | [MVP & Implementation Roadmap](specifications/11-integration-and-validation.md#s11-5) | 已整合 |

## 本次请求中特别保留项

| 保留项 | 核查位置 | 文档结论 |
|---|---|---|
| Thin AGENTS.md，不复述九条 | 06.1–06.2、P03、SOURCES 修订表 | 明确保留 |
| 不拆成大量必读文件来假装 Thin | 06.2、DESIGN 阅读边界 | 明确保留 |
| RESEARCH.md 丰富科学/技术分析 | 01.2、01.4、P02 | 明确保留公式、图表、机制与局限 |
| RESEARCH.md 滚动压缩 | 01 维护、04.4 | 当前综合表达，不无限追加 |
| HISTORY.md 非无限追加 | 04.3–04.4、P05 | Epochs + Recent Events，可综合压缩 |
| Skills 非核心、不要求阶段覆盖 | 06.3、10.4 | Optional，可为零，不设 Router |
| Existing Project 默认非侵入式 | 09.1、09.5 | 保留现有合理结构与工具链 |
| 渐进和授权全面重构 | 09.5 | 三种接入模式及资产、语义、验证/回退边界 |
| external/ 外部仓库 | 09.2 | 与 literature/src/Notes/Runs 分责 |
| 外部版本和修改可追溯 | 09.2、05.3、08.4 | Repository、Revision、Purpose、实际修改/Fork/快照 |
| HITL 默认非阻塞 | 07.4、11.2 E | 只等待依赖工作，无有价值授权工作则暂停 |
| Interactive/Autoresearch 共享知识和执行上下文 | 06.4、07.2、07.4、11.2 | 不另建知识/Mode 系统，切换不扩权 |
| 跨 Session/Agent/Harness/机器/环境恢复 | 08 全章、11.3 | 五层迁移、五类连续性、选择性资产恢复 |
| Runtime 边界 | 07.6、08.5、11.4 | 实际持续、硬限制、互斥、控制需真实机制 |
| 独立可选 Research Kit | 10.1、10.5、08.4 | 独立仓库/环境/版本，Kit 缺失可降级 |
| script-first 两核心候选 | 10.3、11.5 | record_run.py / collect_results.py；未实现 |
| 授权统一 | DESIGN 权限、03.3、07.1 | Roadmap/Next Steps 不授权，Mission 不自扩权 |
| 状态统一 | DESIGN 状态、02.2、03.2、05.3、07.5、08.5 | 不混用 Track/Milestone/Mission/Run/Recovery |
| 证据与复现统一 | 05 全章、P06 | 原始事实/解释/主张分离，复现等级分离 |
| MVP 与 I01 区分 | 11.5、DESIGN 范围 | I02–I06 全部未开展 |
| 未实现/未验证明示 | 各章末、11.4–11.5、REVIEW | V0 不等于 V1/V2/V3 |
| 无法恢复细节与整理决策公开 | SOURCES、CONSOLIDATION | 最终宣告截断；不补写，语义取舍可审查 |

## 覆盖结论的限度

### 后续补充：Specification 10.6

上文 55 子项及“未实施”表述保留 I01 审查语境；本补充不重算或改写原阶段结论。当前增量覆盖如下，静态文档覆盖不等于实际对话通过。

| 子项 | 权威位置 / 入口 | 覆盖与验证边界 |
|---|---|---|
| 10.6.1 Collaborative Conversation Architecture | [10.6.1](specifications/10-research-kit.md#s10-6-1) / 三入口内置 | 主动思考、按主题讨论、重要决策、设计与实施授权分离；V0 文档审查，真实协作 U |
| 10.6.2 Kit Evolution | [10.6.2](specifications/10-research-kit.md#s10-6-2) / [optimize](../../entrypoints/optimize-research-kit.md) | 四层、三范围、问题分类、设计演进、影响同步；真实新对话 U |
| 10.6.3 Project Initialization | [10.6.3](specifications/10-research-kit.md#s10-6-3) / [initialize](../../entrypoints/initialize-research-project.md) | 科研优先、文献/创新性、渐进收敛与初始化、资源授权；真实新对话 U |
| 10.6.4 Adoption & Refactoring | [10.6.4](specifications/10-research-kit.md#s10-6-4) / [adopt](../../entrypoints/adopt-and-refactor-project.md) | 科学/资产/执行、三意图、资产保护、语义验证及后续科研；真实新对话 U |
| 10.6.5 Organization & Continuity | [10.6.5](specifications/10-research-kit.md#s10-6-5) / [README](../../README.md) | 独立上下文、定位/缺失、语言、恢复与低开销；跨 Session U |

可观察场景及状态见 [验证场景](../validation/validation-scenarios.md#entrypoint-conversations)，本次实际检查见 [入口集成报告](../validation/entrypoints-integration-report.md)。

以上表格说明设计语义与交付位置已逐项对应，未将候选工具、流程或场景标为实测通过。55 个子项不是本次新增加的架构模块；覆盖材料是 I01 的审查附件，不是每个科研项目的日常管理要求。
