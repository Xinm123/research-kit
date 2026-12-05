# Design Sources & Recovery Record

> 公开副本：私人消息标识已替换为 SOURCE 编号，详见[公开说明](../validation/PUBLICATION.md)。

> 本文记录设计依据与可恢复范围，不是新设计。整合日期：2026-12-04（Asia/Shanghai）。

[整体设计](DESIGN.md) · [覆盖](COVERAGE.md) · [整理决策](CONSOLIDATION.md)

## 唯一设计来源

原对话：私人设计讨论，链接与原始消息标识不公开。本次用户请求明确要求继续已确认的 Phase 3.1/I01，并规定重要保留项与实施边界。

未使用外部项目、网页研究或通用最佳实践扩展架构。原对话中的参考项目和虚构 LLM Agent 科研案例只作为原设计背景；未把其项目机制另行加入本设计，也未将虚构数值当真实证据。

## 恢复方式与限制

1. 对话读取工具以 `turnLimit=10` 请求，实际只返回末尾五轮，分页返回 `nextCursor=null`、`hasMore=false`。这不是全对话已审阅的证明。
2. 因工具无更早入口，继续只读原对话页面，恢复原则总结、各主题子项、后续修订和确认声明；补齐了工具文本未保留的可视内容，包括 I01–I06、验收清单及场景说明。
3. 本文以来源编号 定位，正文消息经常先声明上一项“正式确认”，再讨论下一项。因此分别列出“设计正文消息”和“后续确认声明消息”，避免把同一消息开头的确认对象误认为其余全文已确认的内容。
4. 确认列索引的是原对话中后续 assistant 的确认声明；本次整合不重新向用户要求逐项确认。它是来源定位说明，不是独立审批记录数据库。
5. 原对话最后的 Phase 3.1 宣告（消息 `SOURCE-001`）可读取正文在“权威性：形成”处截断，截断之后的原句无法恢复。本次不补写。已确认的 11.5 正文仍完整提供交付结构、范围和整合要求，结合本次请求确定 I01 交付。
6. 原聊天排版、动态可视组件、虚构实验数值及完整讨论逐字稿不在本交付中复刻。本交付是语义整合，不是原对话全文存档。未识别出影响本次设计范围的其他未恢复规范条款；此结论不表示逐字保存了全部历史内容。

## Principles 的来源

九条最终汇总：`SOURCE-002`；P01 自主权和证据演进详述：`SOURCE-003`；P05 非无限追加修订：`SOURCE-004`；后期九原则逐项验收：`SOURCE-005`。采用后期验收名称，保持 P01–P09 身份不变，不将更早未收敛的原则草案重新引入。

## 55 个详细子项来源索引

来源编号 可在原对话上下文中定位。此处不构造未经验证的消息 URL 锚点。正文中的路径和 ID 示例若在后期统一，则以修订和 09.4 的推荐约定为准。

<a id="s01"></a>
## S01 — Human Interface

| 子项 | 已确认主题 | 设计正文来源编号 | 后续确认声明来源编号 |
|---|---|---|---|
| 01.1 | Research Dashboard | `SOURCE-006` | `SOURCE-007` |
| 01.2 | Research Mainline | `SOURCE-007` | `SOURCE-008` |
| 01.3 | Research Roadmap | `SOURCE-008` | `SOURCE-009` |
| 01.4 | Research Findings & Analysis | `SOURCE-009` | `SOURCE-010` |
| 01.5 | Exploration & Branches | `SOURCE-010` | `SOURCE-011` |
| 01.6 | Open Questions & Next Steps | `SOURCE-011` | `SOURCE-012` |
| 01.7 | Research Resources | `SOURCE-012` | `SOURCE-013` |

<a id="s02"></a>
## S02 — Mainline, Explore & Branch

| 子项 | 已确认主题 | 设计正文来源编号 | 后续确认声明来源编号 |
|---|---|---|---|
| 02.1 | Research Track Organization | `SOURCE-013` | `SOURCE-014` |
| 02.2 | Research Track Lifecycle | `SOURCE-014` | `SOURCE-015` |
| 02.3 | Track Documents & Storage | `SOURCE-015` | `SOURCE-016` |
| 02.4 | Shared Resources & Execution Isolation | `SOURCE-016` | `SOURCE-017` |

<a id="s03"></a>
## S03 — Research Roadmap

| 子项 | 已确认主题 | 设计正文来源编号 | 后续确认声明来源编号 |
|---|---|---|---|
| 03.1 | Planning Architecture | `SOURCE-017` | `SOURCE-018` |
| 03.2 | Milestone & Status Specification | `SOURCE-018` | `SOURCE-019` |
| 03.3 | Roadmap Evolution & Decision Authority | `SOURCE-019` | `SOURCE-020` |
| 03.4 | Roadmap Documents & Maintenance | `SOURCE-020` | `SOURCE-021` |

<a id="s04"></a>
## S04 — Research Memory & History

| 子项 | 已确认主题 | 设计正文来源编号 | 后续确认声明来源编号 |
|---|---|---|---|
| 04.1 | Research Memory Architecture | `SOURCE-021` | `SOURCE-022` |
| 04.2 | Research Notes & Knowledge Organization | `SOURCE-022` | `SOURCE-023` |
| 04.3 | Research History & Decision Records | `SOURCE-023` | `SOURCE-024` |
| 04.4 | Memory Lifecycle, Compaction & Retrieval | `SOURCE-024` | `SOURCE-025` |

<a id="s05"></a>
## S05 — Evidence & Experiments

| 子项 | 已确认主题 | 设计正文来源编号 | 后续确认声明来源编号 |
|---|---|---|---|
| 05.1 | Research Evidence Architecture | `SOURCE-025` | `SOURCE-026` |
| 05.2 | Experiment Design & Planning | `SOURCE-026` | `SOURCE-027` |
| 05.3 | Experiment Execution & Run Records | `SOURCE-027` | `SOURCE-028` |
| 05.4 | Results, Artifacts & Storage | `SOURCE-028` | `SOURCE-029` |
| 05.5 | Reproducibility & Evaluation Integrity | `SOURCE-029` | `SOURCE-030` |
| 05.6 | Tables, Figures & Paper Evidence Integration | `SOURCE-030` | `SOURCE-031` |

<a id="s06"></a>
## S06 — Agent Interface

| 子项 | 已确认主题 | 设计正文来源编号 | 后续确认声明来源编号 |
|---|---|---|---|
| 06.1 | Agent Interface Architecture | `SOURCE-031` | `SOURCE-032` |
| 06.2 | AGENTS.md Content & Operating Contract | `SOURCE-032` | `SOURCE-033` |
| 06.3 | Context Loading & Capability Selection | `SOURCE-034` | `SOURCE-035` |
| 06.4 | Agent Working Protocol & Maintenance | `SOURCE-035` | `SOURCE-036` |

<a id="s07"></a>
## S07 — Autoresearch Protocol & HITL

| 子项 | 已确认主题 | 设计正文来源编号 | 后续确认声明来源编号 |
|---|---|---|---|
| 07.1 | Research Mission & Authorization | `SOURCE-036` | `SOURCE-037` |
| 07.2 | Autoresearch Loop & Adaptive Planning | `SOURCE-037` | `SOURCE-038` |
| 07.3 | Resource Budget & Stop Conditions | `SOURCE-038` | `SOURCE-039` |
| 07.4 | Human-in-the-loop & Dynamic Intervention | `SOURCE-039` | `SOURCE-040` |
| 07.5 | Mission Lifecycle & Checkpoints | `SOURCE-040` | `SOURCE-041` |
| 07.6 | Autoresearch Runtime & Execution Architecture | `SOURCE-041` | `SOURCE-042` |

<a id="s08"></a>
## S08 — Handoff & Resume

| 子项 | 已确认主题 | 设计正文来源编号 | 后续确认声明来源编号 |
|---|---|---|---|
| 08.1 | Research Continuity & Handoff Architecture | `SOURCE-042` | `SOURCE-043` |
| 08.2 | STATE.md & Minimal Recovery Context | `SOURCE-043` | `SOURCE-044` |
| 08.3 | Cross-session & Cross-agent Resume | `SOURCE-044` | `SOURCE-045` |
| 08.4 | Cross-machine & Cross-environment Migration | `SOURCE-045` | `SOURCE-046` |
| 08.5 | Execution Ownership & Handoff Validation | `SOURCE-046` | `SOURCE-047` |

<a id="s09"></a>
## S09 — Project Structure

| 子项 | 已确认主题 | 设计正文来源编号 | 后续确认声明来源编号 |
|---|---|---|---|
| 09.1 | Minimal Project Structure | `SOURCE-047` | `SOURCE-048` |
| 09.2 | Standard Project Structure | `SOURCE-048` | `SOURCE-049` |
| 09.3 | Progressive Expansion & Optional Components | `SOURCE-049` | `SOURCE-050` |
| 09.4 | File Naming, IDs & Conventions | `SOURCE-050` | `SOURCE-051` |
| 09.5 | Project Initialization & Existing Project Adoption | `SOURCE-051` | `SOURCE-052` |

<a id="s10"></a>
## S10 — Research Kit

| 子项 | 已确认主题 | 设计正文来源编号 | 后续确认声明来源编号 |
|---|---|---|---|
| 10.1 | Research Kit Architecture & Responsibility | `SOURCE-052` | `SOURCE-053` |
| 10.2 | Research Conventions & Reusable Templates | `SOURCE-053` | `SOURCE-054` |
| 10.3 | Research Tools, Scripts & CLI | `SOURCE-054` | `SOURCE-055` |
| 10.4 | Reference Resources & Optional Skills | `SOURCE-055` | `SOURCE-056` |
| 10.5 | Kit Organization, Integration & Evolution | `SOURCE-056` | `SOURCE-057` |

<a id="s11"></a>
## S11 — Integration & Validation

| 子项 | 已确认主题 | 设计正文来源编号 | 后续确认声明来源编号 |
|---|---|---|---|
| 11.1 | End-to-end Research Lifecycle | `SOURCE-057` | `SOURCE-058` |
| 11.2 | Interactive & Autoresearch Scenarios | `SOURCE-058` | `SOURCE-059` |
| 11.3 | Continuity & Portability Validation | `SOURCE-059` | `SOURCE-005` |
| 11.4 | Architecture Acceptance Criteria | `SOURCE-005` | `SOURCE-060` |
| 11.5 | MVP & Implementation Roadmap | `SOURCE-060` | `SOURCE-001` |

## 后续修订的覆盖来源

| 修订 | 来源编号 与确认定位 | 整合处理 |
|---|---|---|
| Skills 无特殊架构地位 | `SOURCE-034`；在 `SOURCE-035` 确认修订版，并在 10.4 延续 | 06.3 改名 Capability Selection；覆盖 06.1/06.2/10 |
| AGENTS.md 尽可能 Thin | `SOURCE-061`、`SOURCE-062`；`SOURCE-036` 确认最终收敛 | 不保留七模块强制结构，不逐条复制九条原则，不增加大量必读附属文件 |
| RESEARCH.md 丰富科学表达 | P02 讨论及 01.1–01.4；01 总体收敛 `SOURCE-013` | 主页保留科学与技术深度，不仅 Dashboard/链接 |
| RESEARCH.md 与 HISTORY.md 不无限追加 | `SOURCE-004`；04.3/04.4 详细规范及后期验收 | 不将 History 设计成 append-only；保留事实与历史真实性 |
| Existing Projects 支持重构 | `SOURCE-063`；`SOURCE-048` 明确确认“包括修订” | 默认非侵入式；授权内渐进式；明确授权全面重构 |
| external/ 外部仓库与版本 | `SOURCE-064`；`SOURCE-049` 明确确认“包括 external/” | 09.2 补充来源、Commit、Patch/Fork、Git 策略与迁移 |
| 非阻塞 HITL、共享科学与执行上下文 | P01/P09、07.4、11.2 | 保留局部阻塞、不扩权、切换不重建知识/重置预算 |
| 跨 Session/Agent/Harness/机器/环境与 Runtime 边界 | 07.6、08.1–08.5、11.2–11.4 | 实际 Job、Owner、预算与资产核查；文档不等于运行控制 |
| 独立可选 Kit、script-first 两工具 | 10.1–10.5、11.5 | 不设强制安装/Skill/CLI；正式依赖须版本追溯；本次不实现 |
| 完整设计交付与实施界限 | `SOURCE-060`，`SOURCE-001` 及本次用户请求 | 仅 I01；不扩展架构、不生成模板/工具/实验 |

## 后续补充来源：Specification 10.6.1–10.6.5

2026-12-04 入口集成沿用同一原对话，按当前 Human 明确实施请求局部整合。该次 `read_thread(turnLimit=10)` 实际返回末尾五个 turns（十条 Human/Agent 消息）、`nextCursor=null`；恢复了下列正文与后续确认声明，未据此声称恢复整个早期聊天。上文“唯一来源/仅 I01”等是原 I01 记录。

| 子项 | 本次可恢复正文 / 确认声明来源编号 |
|---|---|
| 10.6.1 Conversation Architecture | 原独立设计正文不在本次有界返回中；`SOURCE-065` 开头确认并总结四项协作原则；细节采用当前 Human 明确要求，不补造原逐字正文 |
| 10.6.2 Kit Evolution | 正文 `SOURCE-065`；后续声明 `SOURCE-066` |
| 10.6.3 Project Initialization | 正文 `SOURCE-066`；后续声明 `SOURCE-067` |
| 10.6.4 Adoption & Refactoring | 正文 `SOURCE-067`；后续声明 `SOURCE-068` |
| 10.6.5 Organization & Continuity | 正文 `SOURCE-068`；用户明确要求生成三文档并集成，后续整体确认声明 `SOURCE-069` |

当前 Human 请求直接授权在真实 Kit 实施，补充具体资源定位、资产保护与验证要求，并明确不增加设计审批、不启动 I05/I06。以实际本地文件判断此前 I02–I04 完成情况，不以对话中的移交声明代替实施证据。未为本次文档工作引入外部架构或声称开展真实科研验证。
