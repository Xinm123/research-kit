# Specification 02 — Mainline, Explore & Branch

> 已确认设计整合；本章定义科研路线，不定义 Git 分支管理系统。

[整体设计](../DESIGN.md) · [来源 S02](../SOURCES.md#s02) · [Human 展示](01-human-interface.md#s01-5)

<a id="s02-1"></a>
## 02.1 Research Track Organization

采用 **Shared Core, Selective Isolation**。Mainline、Explore 与 Branch 默认共享项目知识、文献、代码、证据、数据、Baseline 和评价基础设施；复杂路线按实际需要独立研究上下文和执行空间，不默认复制整个项目。

三个隔离层次分别判断：科研知识默认共享；科研路线/规划/Mission/执行状态按需独立；代码与实验环境仅在存在冲突或兼容性需求时隔离。机制分析 Branch 可以只需独立 Note，替代方法 Branch 则可能需要独立配置、Run、Checkpoint 或 Worktree。

Track 可独立开展科研、拥有子 Roadmap、被委托给另一 Agent 或机器并支持 Handoff；其依据是完整可访问的科研上下文和授权，而非必须创建新仓库。早期允许项目尚无主线，也允许开放探索逐渐收敛。

<a id="s02-2"></a>
## 02.2 Research Track Lifecycle

科研路线采用稳定身份，逻辑上分开三个属性，不强制每条路线填结构化表。

| 属性 | 词汇 | 含义 |
|---|---|---|
| Role | Explore / Mainline / Branch | 当前在项目中的科研角色 |
| Maturity | Exploratory / Provisional / Established / Under Revision | 当前科研理解的成熟程度 |
| Activity | Active / Paused / Closed | 是否继续投入 |

Established Branch 不自动成为 Mainline；Mainline 也可 Under Revision。Closed、Superseded、Integrated 等叙述中的结束原因不能混成一套新增 Activity 状态。历史里可自然语言说明被何路线替代、为何终止或成果去向。

Explore 升级为 Branch 的依据是科学价值、相对独立目标、可行验证路径、持续投入需求及可用授权资源；不要求已有正面结果。简单变体、一次性消融或临时尝试不必建 Branch。

| 演进操作 | 处理规则 |
|---|---|
| Integrate | 吸收局部发现、模块或分析；Mainline 整体可不变 |
| Promote | 经 Provisional Mainline 和证据评价，将路线提升为主要方向 |
| Spin-off | 发展为独立科研项目，默认 Human 确认，保留来源和相关证据 |
| Pause / Close | 根据价值、证据、成本和优先级暂停或结束，保留重要理由 |
| Reactivate | 新证据或新条件出现时重评旧路线；不能忘记旧失败条件 |

Promote 应综合证据可靠性、科学价值、可行性与风险；不能因一次初步结果频繁切换，也不能固守已被推翻的初始方法。不改变 Anchor 且充分证据、未超授权时，Agent 可自行从 Provisional 提升为 Established，记录并汇报重要变化。Anchor、资源或操作边界变化仍适用 Human 决策规则。

使用统一 Track ID（推荐 `T01`），不采用角色变化即重新编号的 Bxx/Mainline 双身份。角色、标题、顺序和物理路径可变，身份保持；ID 不重新分配。Track 与 Mission、Run、Session 生命周期独立，Mission 完成不等于路线关闭。

<a id="s02-3"></a>
## 02.3 Track Documents & Storage

渐进采用三种组织方式：

1. **Embedded Track**：轻量 Explore 或简单 Branch 直接位于 `RESEARCH.md`，默认起点。
2. **Standalone Track Document**：有独立维护、深入分析或 Handoff 需求时，在 `research/tracks/` 使用 `T02-readable-topic.md` 等语义化路径。
3. **Track Directory**：路线复杂到需多份分析、独立 Roadmap 或材料时扩展为目录；仍复用共享资产。

Track Document 是科研简报，可包含问题、与 Anchor/Mainline 的关系、假设、方法、当前发现、证据、局限和下一步；不规定固定字段或复制 Mission 日志。长期知识放共享 Notes；路线特有深入材料可就近组织。

每项信息只有一个权威位置。独立文档负责细节时，主页保留实质摘要、重要结果及链接；不能维护两份完整 Track 正文。若主线全部内嵌主页，也不为“统一形式”强制再建 Track 文件。

路线角色不编码为物理位置；Promote 后无需从 `branches/` 搬到 `mainline/`。统一推荐 `research/tracks/`，此前对话中的 `branches/` 路径只是较早组织示意。默认不建立 Track Registry，主页与上下文链接足够时不新增索引。

优先逻辑归档：保留原位置与 ID，标明不再活跃、结束理由和关键证据，移出主页活跃全景。仅当阅读与组织确有需要时物理移动，维护引用。拆分也可逆，简单后可合并。

<a id="s02-4"></a>
## 02.4 Shared Resources & Execution Isolation

共享科研事实，分开可能冲突的执行责任。不同 Track/Mission 的 Run 应有唯一 ID、独立输出位置、配置与必要 Job/Checkpoint 引用，防止覆盖。评价协议版本共享但受保护，不能为某条路线获得好结果静默修改。

同一证据可被多个 Track 分析；结论可以不同，引用与条件须一致。共享代码默认在同一合理代码库中；实验性修改冲突时使用 Git Branch/Worktree、独立配置或环境。Git 分支是工程隔离手段，科研 Branch 是科学路线，两者不一一对应。

Mission State 按需独立，单 Mission 默认一个主要执行者。多 Agent 或多 Job 真实并发时，需处理 Owner、冲突修改、预算在途承诺和重复实验。Markdown 声明不是互斥锁，实际协调机制由 Runtime/环境按需提供。

Branch 不自动获得新预算，不要求固定探索比例。共享资产改变时，仅重新评估受影响路线与实验；不同正式评价版本的结果明确区分。

## 维护、恢复与验收

重要角色转换保存原路线、触发证据、决策理由、剩余不确定性和资源/规划影响；已有 Note 完整说明时无需另写决策报告。暂停或结束保留有价值的负面结论，防止接管后重复踩坑。

未来验证应覆盖：无成熟 Mainline 的探索、Explore 升级、Branch 局部整合及 Promote、关闭与重新激活、单 Agent 交替推进多路线、必要执行隔离及独立 Handoff。本次仅完成设计检查，未验证并发、跨机器接管或研究质量。
