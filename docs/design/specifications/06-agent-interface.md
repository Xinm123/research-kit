# Specification 06 — Agent Interface

> 已合并 Skills 降级与 Thin Instructions 的后续修订。早期七模块/Skill Routing 讨论不构成最终强制结构。

[整体设计](../DESIGN.md) · [来源 S06](../SOURCES.md#s06) · [修订记录](../CONSOLIDATION.md)

<a id="s06-1"></a>
## 06.1 Agent Interface Architecture

最终采用 **Thin Instructions, Rich Research Knowledge, Autonomous Agent**。`AGENTS.md` 是统一 Agent 工作入口，定义 Minimal Operating Contract + Workspace Map，不是 Research Manual 或完整系统 Prompt。

Human 与 Agent 使用不同入口，但共享科研知识和证据。完整设计、可选通用参考、项目科学知识、当前执行状态具有不同作用；不能把它们都变成常驻 Instructions。Agent 根据科学任务自主获取必要材料。

核心行为/权限约束始终适用，详细科学方法与上下文按需读。不同 Harness 可通过薄适配读取 canonical `AGENTS.md` 或必要资源，不复制多套相互漂移的知识和规则。Agent 内部 Memory、原生 Session Resume 可增强效率，但不作为唯一持久资产。

<a id="s06-2"></a>
## 06.2 AGENTS.md Content & Operating Contract

只保留三类核心职责：必要工作约束、上下文导航、基本自主工作与维护/连续性约定。实际可涵盖科研诚信、权限边界、项目特有限制、稳定执行入口、知识/证据纪律和必要恢复规则。目录导航只列真实存在的重要入口。

下列内容应引用所属位置：Research Question/Mainline/进展 → `RESEARCH.md`；当前 Mission、预算与状态 → 执行上下文；环境与复现命令 → `README.md` 和真实配置；详细方法 → 项目知识或按需参考资源。

不放入完整九条 Principles、全部 Specifications、日常日志、实验结果、详细科研流程、全量 Skill 清单或固定任务到 Skill 映射。Principle-preserving, not Principle-repeating：保留对行为有实际作用的提炼规则，无需 P01–P09 编号或逐条对应。

早期讨论的 Project Orientation、Operating Principles、Authority、Workspace Map、Workflow Routing、Knowledge/Evidence、Execution/Continuity 是逻辑职责，后续已收敛，不要求全部展开为七节。其中 Workflow Routing 的最终含义是 **Research Activities & Available Resources**，不是强制 Skill 层。

Thin 衡量必要指令总量，不能将长文拆成大量必读 `RULES.md`、`WORKFLOW.md` 等来获得表面精简。默认约 40–80 行只是软参考，简单项目可更短，复杂约束可合理增加；不设硬性行数和固定章节。仅在稳定工作约定变化时更新，不随普通科研进展反复改写。

<a id="s06-3"></a>
## 06.3 Context Loading & Capability Selection

原名 Context Loading & Skill Routing，已按确认修订为 **Research-centric, Agent-driven, Capability-agnostic**。

Agent 围绕 Human Intent / Research Objective，自主选择 Native Capabilities、Tools、Scripts、References、Templates 和 Optional Skills。它们是可利用资源，Agent 与科研活动之间不需要额外 Skill Router。某阶段没有 Skill、一个 Skill 跨多个阶段、直接用工具或 Agent 自行形成流程都符合设计；Research Kit 不完善也不阻止项目开展科研。

科研意图和任务复杂度决定读取深度：局部任务只读相关约定与材料；深入科研加载 Mainline、相应 Note、证据和历史；恢复长程 Mission 则增加 Contract、State、实际 Job、预算和环境核查。这是渐进策略，不要求每次从全部文档顺序启动。

核心约束持续有效，科学上下文按任务读取，执行上下文按授权与恢复需求读取。重要操作前核查相关信息的新鲜度，不能把旧 Next Action 或陈旧状态当作不可修改命令。缺少某工具/Skill 时判断可替代路径与实际受限范围，明确缺失，不虚称能力。

五阶段是科学活动框架，不是 Kit 需实现的五模块，也不要求阶段覆盖率或最低自定义 Skill 数。无需独立 Context Manager、Skill Router 或强制能力发现基础设施。

<a id="s06-4"></a>
## 06.4 Agent Working Protocol & Maintenance

采用 **Goal-driven Working Protocol + Embedded Maintenance + Significance-oriented Reporting**。理解目标和约束，判断有价值行动，执行、分析、整合并重评，是逻辑科研循环，不是固定工作流引擎。

Interactive、Delegated、Autoresearch 主要体现 Human 参与程度与获准自主范围；共享科学认知、证据、规划和必要执行状态，不要求显式模式文件。Agent 积极提出任意层级建议，在授权内自决，对重要科学变化保存依据并汇报。

行动以科学价值和信息增益为中心，兼顾成本、风险和资源；研究停滞时重评问题、方法与证据，而非制造工作或只追求指标。普通局部问题主动解决，只有无法自行恢复的必要决策、授权或资源阻塞才请求 Human。

分开沟通、持久科学知识与执行状态：向 Human 汇报有何发现、为何重要、证据与局限、下一步建议；Note/主页保存长期认知；State 保存恢复信息。一次回复不自动成为完整科学记忆，也不要求每次汇报落地一份报告。

维护只更新实际受影响资产，优先局部修订而非新建文件。Run 完成、Task 完成、Mission 完成与科研目标达成分别判断。自查深度与科学影响和操作风险匹配，不要求对每个小动作进行全系统审计。

## 验收与限制

未来检查 Agent 是否可用少量稳定指令主动科研，按任务渐进加载，保持证据诚信和授权，维护共享认知且避免过量文档。I01 不生成项目 `AGENTS.md` 模板、不安装 Skills、不配置 Harness，也不宣称已降低 Token 或维护成本。
