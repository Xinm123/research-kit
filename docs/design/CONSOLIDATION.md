# Consolidation Decisions & Limits

> 本文记录 I01 整理行为，不是新的科研架构规范或追加确认流程。

[整体设计](DESIGN.md) · [来源](SOURCES.md) · [覆盖](COVERAGE.md) · [审查](REVIEW.md)

## 整合依据与冲突处理

以已确认九条 Principles、11 项 Detailed Specifications、后续明确修订与本次用户请求为边界。后续修订覆盖较早被替换的表达；保留有用语义，不让旧方案与最终方案并列为要求。原对话是设计资料，未将其中“接下来进入……”等聊天推进语句当成本次实施指令。

设计正文按组件职责组织，不按聊天轮次排列。每个子项保留稳定原编号和标题，定义跨章术语、职责与共享边界，以链接衔接，避免多处维护完整副本。没有加入新的科研平台、对象系统、运行层或实施里程碑。

## 具体整理决策

| 整理项 | 处理 | 性质与依据 |
|---|---|---|
| Principle 名称 | 稳定 P01–P09；P01 用完整 Autoresearch-capable，P07 用 Minimal Overhead，P08 用 Extensible, Portable & Agent-agnostic | 统一后期 11.4 验收名称；P07 早期 Minimal Administrative Overhead、P08 Extensible & Agent-agnostic 等作为同义历史名称，不新增原则 |
| AGENTS.md 逻辑模块 | 将早期七模块保留为职责背景，最终采用 Minimal Operating Contract + Workspace Map | 执行后期 Thin 修订；不要求七节、九原则编号或常驻完整设计 |
| Context Loading 名称 | 06.3 使用 Capability Selection，Workflow Routing 收敛为活动与资源指引 | 已确认的 Skills 降级修订覆盖旧 Skill Routing 方案 |
| 科研文档深度 | 保留 Mainline 七逻辑信息、Findings 充分科学分析及主页实质内容 | 整合 P02 与 01；不以简短摘要替代分析深度 |
| 历史与状态 | Living Knowledge、Curated History、Raw Records、Rolling State 分别维护 | 保留 P05/04/08 的不同生命周期；非无限追加不等于删除事实 |
| 文件路径 | 采用 11.5 建议的 docs/design 文件名；Track 用 research/tracks/，独立 Roadmap 推荐 research/ROADMAP.md | 后期结构统一早期 branches/、不同存放示例；均非强制存量项目迁移 |
| ID 示例 | 新项目统一 T01、M01、M01.1、MS-001、RUN-001，正式 Run 代替早期虚构 EXP 引用示例 | 采用 09.4 的后期推荐，不改变对象身份语义；不实施 ID 工具、不强迫 Existing Project 改名 |
| 状态词汇 | 按 Track/Milestone/Mission/Run/Recovery 分开；说明逻辑维度，避免复合状态系统 | 统一既有语义；不冻结未确认软件 Schema、Run 枚举或字段大小写 |
| Blocked 与 Unknown | Blocked 说明当前活动/恢复受限，Unknown 说明事实未核实；均不能代替实际 Job 控制 | 整合 07/08/11，保留局部阻塞和 Last Known State 边界 |
| 恢复协议 | Orient 等五动作与 Read → Verify → Reconcile → Reassess → Continue 作为同一逻辑过程的两种表达 | 后期 11.3 总结 08.3，不新增第二套恢复机制 |
| 授权表述 | Human 确认与明确预授权均按实际适用范围；提议、决策、操作与资源分开 | 避免把每项未来动作都增加一轮审批，亦不把模式/目标变更当扩权 |
| 全面重构 | 默认非侵入式，同时支持授权内渐进与明确授权全面重构 | 落实 Existing Projects 修订，保留资产、证据、语义、验证和回退能力 |
| external/ | 纳入 09.2，补足外部来源、Commit、用途、实际修改与代码恢复 | 落实外部仓库修订；不将 external/ 混同 Kit 或 literature/ |
| 可选 Kit 与正式依赖 | Kit 不必在线/已安装即可理解项目；真正影响实验的工具必须可恢复版本 | 同时落实松耦合与复现要求，不将二者解释成矛盾 |
| 两核心工具 | 只保留 record_run.py / collect_results.py 候选职责、边界与未来测试要求 | 来自 10.3/11.5；无新 CLI 参数、实现或 Schema 冻结 |
| 虚构示例 | 去除无关数字、伪 Run/Commit 和完整案例；保留其解释的职责、场景与科学条件 | 系统性整合而非聊天拼接；没有创建示例项目或真实实验记录 |
| 验收材料 | 在 11 中保留协作 A–I、CV-01–12、AC-01–18、20 项 Checklist 和 V0–V3 | 保留完整验收语义；本次只进行文档检查，实测项均未通过/未执行 |
| 审查附件 | 加 SOURCES、COVERAGE、CONSOLIDATION、REVIEW，根 README 仅作交付导航 | I01 文档可追溯与可维护的编辑安排，不是科研项目新增必需文件 |
| 版本与时间 | 标注交付日期和 I01 范围，不指定虚构 Release Tag/Commit/工具版本 | 本次未初始化/提交 Research Kit 仓库，也未发布 MVP |

## 不能恢复的原文

原对话最后一条 Phase 3.1 宣告在“权威性：形成”处截断，后续原句无法恢复；不将推测文字补作已确认原文。交付结构和完整整合要求由此前已确认 11.5 与本次明确请求支持，见 [来源记录](SOURCES.md)。

原对话中的动态可视组件没有逐样式复制；相关规范性文本、场景与里程碑语义已恢复。虚构例子的每个数值和公式排版不构成本交付的科学事实。当前没有识别出其他阻止 I01 设计整合的规范缺口，但本包不是全部聊天的逐字档案。

## 保留为待实现或项目决定的内容

未确定的最终 Run Schema、唯一 ID 生成、CLI 参数、黑盒配置采集、资源计量/硬限制、存储 URI、清理阈值、图表 Manifest、Launcher 接口、分布式锁与环境适配，均不在本次补定。科学统计阈值、误差、重复次数和评价条件按真实项目确定，不填入跨项目统一值。

约 40–80 行 AGENTS、简单 State 10–20 行/普通 Mission 20–60 行、主页阅读时间均保留为软性参考；不升级为验收硬门槛。推荐目录、工具名、模板清单与后续里程碑保留“推荐/候选/按需”性质。

## 实际范围声明

本次只创建 Markdown 设计交付、来源/覆盖/整理/审查文档和可下载 ZIP。未生成项目模板、Conventions 实施文件、工具、Examples、测试套件、真实科研项目或实验；未安装 Skills、克隆 external 仓库、配置 Runtime 或开展自动科研。I02–I06 均未开展。

文件与链接检查、覆盖对照和逻辑审查只能支持 V0 文档结论。未来实现若发现设计问题，应基于实际证据修订；重大架构变化需回查九条 Principles 和权威规范，不在 I01 整理时静默扩展。
