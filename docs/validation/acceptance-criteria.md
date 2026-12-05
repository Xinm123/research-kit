# I02–I04 acceptance criteria

设计依据为 [现行 Specification 11](../design/specifications/11-integration-and-validation.md)。本文件保留 I02–I04 及入口集成阶段的验收结果，各项结论仅适用于所述范围；设计文档可继续演进，历史结果不自动代表后续版本已经通过验证。V0=设计/静态检查，V1=组件实际执行，V2=真实协作场景，V3=真实科研评价。本次示例走查记 **W（设计走查）**，不冒充 V2。

## Milestone exit criteria

| Milestone | 本次检查 | 可审查依据 | 边界 |
|---|---|---|---|
| I02 Core Kit | 少量必要约定、六模板、真实导航与初始化/接入说明 | [Kit README](../../README.md)、[Conventions](../../conventions/RESEARCH_CONVENTIONS.md)、[模板](../../templates/RESEARCH.md)；临时目录实例化/接入检查见报告 | 模板需随真实研究适配，不是自动初始化服务 |
| I03 Example-driven Validation | 四文件早期示例与有实质分析的实验型示例，场景逐项走查 | [场景记录](validation-scenarios.md)、[两个示例](../../examples/minimal-project/RESEARCH.md) | W，不验证真实科研、长期体验或无人值守 |
| I04 Minimal Tools | 独立可执行工具；事实诚实、ID 无覆盖、失败/中断可见、可重建 CSV、必要测试与 smoke | [接口](../tool-interface.md)、[实际报告](implementation-report.md)、[record tests](../../tests/test_record_run.py)、[collect tests](../../tests/test_collect_results.py) | 标准库；有限本地进程控制，非预算/多机 Runtime |

## Principles 对照

| 原则 | 本次可查落实 | 当前证据等级 |
|---|---|---|
| P01 Human-directed / Agent-driven | 模拟 Contract 与非阻塞待决事项；不自扩权限 | W |
| P02 Human-first | 两个主页含科学问题、技术解释、竞争机制、目标和缺口 | V0/W；Human 阅读体验未实测 |
| P03 Shared knowledge | 同一 Note、Run、State，不建 mode knowledge | V0/W |
| P04 Adaptive Mainline | T01 负面反例、T02 Explore→Branch→Provisional，ID 不变 | W |
| P05 Curated memory | History 研究时期+近期决定、主题负面分析；非 Session 日志 | W；长期压缩未验证 |
| P06 Evidence | 实际运行记录、配置来源、dirty 限制、CSV 原始保护 | V1 工具；科学严谨性 W/未验证 |
| P07 Minimal overhead | 最小四文件，无必需 State、数据库、Skills 或统一 CLI | V0/V1 实例化；长期维护成本未验证 |
| P08 Portable | 相对链接、标准 JSON/YAML、两个独立脚本，Kit 可移除 | V1 本地临时复制；跨机/其他 Harness 未验证 |
| P09 Resumable | 模拟恢复问题与累计预算；SIGINT/SIGTERM/SIGKILL last-known 测试 | V1 信号；真实科研恢复 W/未验证 |

## AC-01–18（沿用 I01 ID）

| ID | 目标 | 本次结论及限制 |
|---|---|---|
| AC-01 | New Project | V1 四文件复制与真实路径检查；W 早期科研内容，非 Human 科研体验 |
| AC-02 | Existing Project | V1 临时 legacy 项目整合，代码/依赖/原规则 hash 保留；真实成熟项目未验证 |
| AC-03 | Authorized Refactoring | V1 授权范围内临时 fixture 搬迁前后输出一致；真实项目重构未验证 |
| AC-04 | Human Interface | W 丰富单入口；Human 阅读评价未验证 |
| AC-05 | Interactive | W 同一主题记录竞争解释；真实协作未验证 |
| AC-06 | Autoresearch | W 模拟授权循环与预算；实际持续科研未验证 |
| AC-07 | HITL | W 局部等待；V1 本地信号转发，真实 Human/远程控制未验证 |
| AC-08 | Explore & Branch | W 角色演进与共享资产，非真实效能证据 |
| AC-09 | Roadmap | W M01 可由证伪完成、M02 保留 Gap、M03 需授权 |
| AC-10 | Research Memory | W 负面条件和历史理由；长期维护未验证 |
| AC-11 | Evidence Traceability | V1 toy Run→metrics/config/hash 可查；科学 Claim 为虚构，不声称验证 |
| AC-12 | Reproducibility | V1 确定性工具 fixture；真实模型/数据/环境复现未验证 |
| AC-13 | Tables & Figures | V1 可重建 CSV，未生成/验证正式科研图表 |
| AC-14 | Paper Writing | W 过强 Claim 揭示 M03 Gap；真实论文未验证 |
| AC-15 | Handoff & Resume | W 从共享材料恢复；新 Agent/机器实际接管未验证 |
| AC-16 | Research Kit | V1 独立本地工具和临时项目复用；多 Harness 未验证 |
| AC-17 | Progressive Expansion | W 最小四文件到按需 Note/Track；无强制空目录 |
| AC-18 | Failure Recovery | V1 错误、缺失、无效类型、重复 ID、信号和原始保护；多机并发/硬预算未验证 |

## 不得以本次完成替代的验收

严格边界仍是诚信、有效授权、评价完整性、原始证据保护、真实恢复事实和累计资源。组件测试不能放宽这些要求。没有开展 I05/I06、真实科研、昂贵 GPU/API、多 Agent/runtime extensions，也未承诺自动 Session 续接、预算硬限制、跨机器互斥、真实远程 Job 接管。交付可用于开始试用（I02–I04 范围），不宣称整个架构已达到 V2/V3 或 Research Validated。

## 后续增量验收：Specification 10.6 Entry Documents

本节与上文 I02–I04 历史结果分开。三份入口已创建并集成到真实 Kit，验收依据为 [10.6.1–10.6.5](../design/specifications/10-research-kit.md#s10-6)。

| 交付/检查 | 可审查依据 | 结论的边界 |
|---|---|---|
| 三入口独立上下文 | [optimize](../../entrypoints/optimize-research-kit.md)、[initialize](../../entrypoints/initialize-research-project.md)、[adopt/refactor](../../entrypoints/adopt-and-refactor-project.md) | V0/W：英文正文内置背景、资源发现、场景分析、协作/授权、首轮与恢复；真实 Agent 行为未验证 |
| 权威设计与导航 | Specification 10.6、DESIGN/COVERAGE/SOURCES 补充、根 README Getting Started | V0：链接/路径检查及语义走查见本次报告；README 含通用中文 prompt 与示例 |
| 原资产保护 | 本次前后 SHA-256 对照、no-index diff、Git 状态 | 仅允许声明的文档变化；AGENTS、工具、测试、示例、旧验证证据与历史报告均保持；实际 Kit 仍非 Git 仓库 |
| 对话效果与连续性 | [EP-01–09 场景](validation-scenarios.md#entrypoint-conversations) | 三入口分别实跑均 U；Fresh Agent、授权转换、跨 Session、长期低开销没有执行，不计 V2/V3 通过 |

实际执行的静态检查、范围与未验证项见 [入口集成报告](entrypoints-integration-report.md)。未启动 I05/I06、额外功能或实验工具变更。
