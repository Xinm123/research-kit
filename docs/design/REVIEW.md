# I01 Review — Coverage, Consistency & Delivery

> 审查日期：2026-12-04（Asia/Shanghai）。结论仅适用于本次 Markdown 设计整合；未进行组件、运行场景或真实科研验证。

[整体设计](DESIGN.md) · [覆盖矩阵](COVERAGE.md) · [来源](SOURCES.md) · [整理决策](CONSOLIDATION.md)

## 1. 设计覆盖检查

| 检查 | 结果 | 可审查依据 |
|---|---|---|
| 九条 Principles | 9/9 已在文档整合 | PRINCIPLES；COVERAGE 的原则责任映射 |
| Detailed Specifications | 11/11 主题、55/55 子项保留稳定编号 | 各规范同号章节；COVERAGE 全部子项链接 |
| 来源定位 | 55/55 子项有正文消息与后续确认声明 ID | SOURCES；后续修订单列覆盖 |
| 本次特别保留项 | 22 项逐项对照已有位置 | COVERAGE 特别保留项表 |
| 未来协作验收 | 9 个场景保留 | 11.2 A–I，均待验证 |
| 未来连续性验收 | 12 个场景保留 | 11.3 CV-01–12，均待验证 |
| 未来功能验收 | 18 项能力保留 | 11.4 AC-01–18，均待验证 |
| 系统清单 | 20 项未勾选 | 11.4；未用文档覆盖冒充实测通过 |
| 实施路线 | I01–I06 及 Exit Criteria 保留 | 11.5；仅实施 I01 |

覆盖对照检查的是已确认设计的语义和职责，没有把虚构案例的数值、原聊天样式或重复讨论作为必须保留的实现要求。最终 Phase 3.1 宣告截断的原文无法恢复，已在 SOURCES 与 CONSOLIDATION 中披露，未补写。

## 2. 交叉一致性检查

下表记录本次按职责对照后的结论，不是未来系统测试结果。

| 跨章关系 | 核查与统一结论 |
|---|---|
| Rich Knowledge / Thin Context | 01 保留科学技术与分析深度；04/06 以渐进读取降低必要上下文，不限制知识规模；完整设计不强制常驻 |
| Human Authority / Agent Autonomy | DESIGN、03、07 均区分提议、科学判断、操作和资源；Flexible Mainline 不意味着改变 Anchor 或超范围；明确预授权继续有效 |
| Stable Anchor / Adaptive Mainline | 01/02/03/07 对 Anchor、Track、Provisional/Established 演进一致；重要变化有证据与理由 |
| Growing Memory / Bounded Documents | 01/04/08 将 Living Knowledge、Curated History、Raw Evidence、Rolling State 分责；History 不变成 append-only |
| Single Source / Multiple Views | 05 保护原始事实，01/04/论文允许综合表达；CSV 可重建；没有第二套 Agent 科研知识库 |
| Rigor / Minimal Overhead | 05 按主张提高严谨性，自动机械记录；无每 Run/每 Session 强制报告；缺失不伪造 |
| Standard Structure / Existing Projects | 09 标明成熟参考树、最小双入口与四文件推荐；默认非侵入式，支持授权内渐进和明确授权全面重构 |
| Shared Kit / Project Independence | 08/10 保留 Kit 缺失降级与真实科学依赖版本恢复；不自动同步项目或扩大共享 Kit 修改权 |
| Autoresearch / HITL | 07/11 共用知识、Contract 和必要执行状态；只等待依赖工作；暂停期望与实际 Job 控制分开 |
| 状态分层 | Track 属性、Milestone 推进/结论/证据、Mission Lifecycle、Run 事实与有效性、Recovery Outcome 分开，不新增统一状态机 |
| 生命周期与身份 | Track、Milestone、Mission、Run、Session 解耦；模式/机器/Agent 切换不重新编号或重置预算 |
| 预算事实 | 07/08/11 一致累计 Consumed 与 Committed；Available 非只减已消耗；未明确预算不代表无限 |
| Runtime 边界 | 07/08/11 不把后台实验当持续 Autoresearch，不把 Owner 文档当互斥，不把 State 当实时事实或实际停机 |
| 外部实现与依赖 | 05/08/09 对 external Repository/Revision/Patch、实际实验代码和选择性恢复保持一致；external 不混同 Kit |
| 验证与交付成熟度 | V0–V3 与 Design Complete / MVP Usable / Research Validated 分开；I01 不宣称达到后两者 |

本次没有发现必须通过新增中央科研管理系统解决的设计矛盾。仍需实证判断的知识综合质量、恢复成本、科研判断、Runtime 持续/控制、并发与资源强制能力均继续列为未验证，未在文档审查中视为已解决。

## 3. 文件与链接检查

检查最终交付包的 UTF-8 Markdown、稳定文件名、55 个子项锚点、9 个 Principle 锚点、相对文件链接、显式锚点目标、代码围栏配对、表格列数、验收条目数量及目录实施范围。最终机械检查统计见本节末尾结果；相对链接核查不依赖联网。

已进行的检查属于文档静态验证，不执行文中命令、不运行候选科研工具，不调用真实科研资源。没有安装或实施模板、Skills、Launcher、Scheduler、外部仓库或实验。

最终检查结果：

- 18 份 UTF-8 Markdown 文件，含 13 份核心设计文档、4 份来源/覆盖/整理/审查附件和 1 份根导航。
- 173 个相对链接均可定位现存文件及所指显式锚点；81 个显式锚点无重复。
- 56 个 Markdown 表格列数一致，代码围栏成对，文件无缺失换行或文本替换字符。
- 11 份规范的子项数为 7/4/4/4/6/4/6/5/5/5/5，共 55；九条 Principle、55 条来源索引及全部验收数量相符。
- 交付目录仅含 Markdown；没有混入项目模板、代码工具、原对话抓取、中间资料或真实实验产物。
- 最终检查未发现失效的相对文件/锚点链接、缺失子项或数量错误。

## 4. ZIP 交付检查

ZIP 保持 `research-workspace-design/docs/design/` 相对结构，包含根导航和全部设计/审查 Markdown，不包含中间资料、抓取内容或生成过程文件。已检查 ZIP CRC，并将每个压缩条目内容逐字节与最终目录文件比较；结果由交付时检查确认。

## 5. 仍未实现或验证的能力

- V1：模板实例化、Run Record Utility、Result Aggregator、失败处理和必要组件操作均未实施。
- V2：Interactive/Autoresearch、HITL、Branch、Runtime 长程、预算硬限制、异常中断、并发和跨环境接管均未实测。
- V3：未开展真实科研试用，尚不能据此证明科研质量/效率、知识压缩、Token 成本或连续性收益。
- 具体 Run Schema、CLI 参数、ID 分配、黑盒实际配置采集、存储 URI、Launcher 与锁等仍按原设计留待实际需求和实现决定。

I01 的完成含义是：已有设计被统一为可访问、可维护、可追溯的文档，并完成本次覆盖与逻辑审查。它不代表 MVP Usable 或 Research Validated，也不额外授权后续实施。
