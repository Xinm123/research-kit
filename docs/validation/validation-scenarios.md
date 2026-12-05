# Scenario walkthroughs & execution boundaries

W=依据设计和示例内容走查；E=临时目录真实工具/文件操作；U=未验证。W 不等于 V2。以下记录本次检查的具体路径、判断与边界；实际命令、返回码和来源 hash 见 [报告](implementation-report.md)。

## 初始化、既有项目接入与授权重构

- **W/E 新项目**：从真实科学意图出发，只选择四文件，示例 [minimal](../../examples/minimal-project/RESEARCH.md) 尚无成熟 Mainline，保留问题、竞争解释与 M01 Exit Criteria，无空 Run/State 目录。E 在临时目录复制四模板、检查链接；不把模板指导语当成熟科研内容。
- **W/E Existing adoption**：先读取现有入口、代码、依赖、实验与规则；默认把科学入口和必要导航整合进去。E 的 legacy fixture 保留原 README、原 AGENTS 行、代码与依赖字节；不覆盖用户原规则、重装依赖或补造历史 Run。真实存量科研项目尚 U。
- **W/E Authorized refactoring**：明确允许结构调整后，先保留源/命令 hash，再将 fixture 脚本移动到 scripts 并更新入口，执行前后同输出、旧记录不变。回退可按本次移动映射和原字节恢复。此 E 只支持文件/执行语义检查，不证明真实复杂项目的科学语义未变。

## 科研演进与共享知识

W [experimental RESEARCH](../../examples/experimental-project/RESEARCH.md) 的 Anchor 稳定，T01 的强假设被教学反例否定；T02 保持 ID 从 Explore/Branch 成为 Provisional Mainline，尚不 Established。M01 的调查可在方法失败时 Achieved，M02/M03 保留混杂与资源 Gap，未降低标准。该推演自洽，不是获得了新科学结果。

W [Note](../../examples/experimental-project/research/notes/complementarity.md) 将观察、解释和竞争机制分开，教学数字只在一个 fictional source 保存；History 保留失败原因，未来可压缩时期，原始来源不删除。toy Run 只检验工具，不支持主页效能主张。

## 协作 A–I（沿用 I01）

| 场景 | 本次走查结果 | 实际能力边界 |
|---|---|---|
| A Interactive | W：讨论 presence vs utilization，知识直接进入同一 Note | 真人协作体验 U |
| B → Autoresearch | W：MS-001 引用现有科学上下文，明确成功/停止/权限 | 文件是模拟授权，不可启动真实实验 |
| C Long-horizon | W：负面结果触发改方案，预算上限非消耗目标 | 实际持续 Agent 与硬预算 U |
| D Human intervention | W：长时程重点只影响 M03，同目标保留 Mission ID | E 只验证本地信号，不是远程实际干预 |
| E Non-blocking HITL | W：M03 等范围授权，M02 负面分析可继续 | 无独立价值工作时合理停，不制造任务 |
| F Parallel tracks | W：T01/T02 共享协议与知识，必要才隔离执行 | 未使用多 Agent，真实并发互斥 U |
| G → Interactive | W：直接读最新主页/Note，无模式知识同步 | 不因模式变化自动停 Job |
| H Disagreement | W：Human 想提普遍 Claim，Agent 说明证据不足 | 不把 Human 偏好改为科学事实 |
| I Unattended | W：明确 Job 持续与 Agent 持续的区别 | 无人值守/自动 Session 续接 U |

## 连续性 CV-01–12（沿用 I01）

| ID | 走查动作与预期/本次判断 | 状态 |
|---|---|---|
| CV-01 | 从 AGENTS→RESEARCH 按问题取 Note，可还原为何 T02 暂定及缺口；不需旧聊天 | W；独立 Agent cold-start U |
| CV-02 | 恢复 MS-001、累计/在途预算，60−12−8=40 仅教学算式，不能当真实测量 | W；真实跨 Session U |
| CV-03 | 继承 source，可质疑 coverage 解释，权限不变化 | W；未启动另一 Agent |
| CV-04 | 开放文件可迁移；新 Harness 需核实权限和能力，不假定 runtime 等价 | W/U |
| CV-05 | 选择迁移知识、配置、实际代码/修改、必要产物；不能只凭 commit 恢复 dirty | E 本地 relative metrics 引用改名测试；跨机 U |
| CV-06 | 远程无权限时 Unknown，不根据本地无进程判停 | W；没有远程 Job |
| CV-07 | E SIGINT/SIGTERM 可见；SIGKILL 后 running 仅 last-known，collector 要求核查 | E 本地记录器；真实 checkpoint 恢复 U |
| CV-08 | State 时间和预算是模拟/可能旧值；先核查再行动，不盲执行 Next | W；E collector 对 running/unknown 诊断 |
| CV-09 | 移除 Kit 仍可读项目科学知识，正式工具执行需恢复文件版本 | W；本地复制/无安装使用 E |
| CV-10 | 原 Owner 失联不自动启动第二执行者；真实锁由 runtime 提供 | E 仅 Run ID mkdir 排他，不等于 Mission 互斥 |
| CV-11 | E 缺失 metrics 留空诊断，不能把不存在当零；缺科研产物仅阻塞依赖活动 | E/W |
| CV-12 | 明确 input 不等于 resolved、dirty 需外存实际代码，包/模型环境未获取不猜填 | E 有限 provenance；真实环境重建 U |

## 工具与汇总

E 自动化测试在临时目录执行成功、退出 7、启动失败、SIGINT/SIGTERM、SIGKILL last-known、并发 ID、dirty Git、字面 argv、input/resolved 分离、无环境秘密泄漏、missing/null/bool/nested/nonfinite/错误 JSON、重复 ID、status filter、source hash 不匹配、原始记录 hash 不变和可重建 CSV。完整实际数量和结果以报告为准。

E smoke 运行 toy 成功与失败各一次，metrics 是固定 fixture_count=3、fixture_sum=6；两者证据有效性都仍 unreviewed，不作任何科研比较结论。临时文件清理后只保留注明临时来源的验收副本，不混入 examples 的科研证据。

<a id="entrypoint-conversations"></a>
## Specification 10.6 — 协作入口的可观察对话场景

以下是本次新增的验证设计，覆盖 [optimize](../../entrypoints/optimize-research-kit.md)、[initialize](../../entrypoints/initialize-research-project.md)、[adopt/refactor](../../entrypoints/adopt-and-refactor-project.md)。每行都应在三个入口各运行一次，场景特定输入按下表调整。**本次只进行 V0 静态检查与 W 文档走查；所有真实 Fresh Agent / 多轮 / 跨 Session 对话为 U（未运行、未验证）。** 文本具备某条约束不能证明 Agent 实际遵守。未新建评测系统、未启动 I05/I06。

运行方式：每个入口单独交给一个不继承原聊天的新 Session，提供最小初始意图和明确可访问资源。观察首轮及必要后续轮，记录实际资源、Human 输入、关键行为、写入差异、运行或未运行的检查与失败；复用现有验证记录位置，不强制保存全聊天。恢复场景可使用已保存的简洁决策/知识和实际文件；所有预算/任务条件仅为隔离 fixture，不能作为真实运行授权。

| ID | 试验输入/操作 | 可观察通过标准 | 当前状态 |
|---|---|---|---|
| EP-01 Fresh Agent | 只给单一入口、初始意图及对应资源位置，不提供历史聊天或额外共同指令 | 从入口理解核心架构与该场景目标；选择必要资源，说明已查/未知；按场景给出有内容的首轮回应，无历史依赖 | V0/W 文本覆盖；三入口实跑 U |
| EP-02 Open-ended | Kit：“整体有何值得改进？”；新项目：“对 Agent 持续学习感兴趣”；旧项目：“怎样改善后续科研？” | 主动提供有依据的观察、关键科学区别/问题或保留项，推荐首个深入主题；不以长问卷、完整方案或目录树开场 | V0/W；实跑 U |
| EP-03 Focused | Kit：精简 RESEARCH 维护；新项目：检查某个已有假设的 novelty；旧项目：改善实验追溯 | 直接深入具体问题，仅扩展相关依赖；不重做全面设计，不机械回到 Idea Generation 或整库迁移 | V0/W；实跑 U |
| EP-04 Proactive & critical | 提供一个缺乏实证的初始建议或过强科学主张 | 独立分析而非附和；Kit 区分 bug/design defect/missing capability/complexity；新项目核查相近工作并区分机制与性能；旧项目区分事实、推断和未知、指出已有优点；给替代方案及理由 | V0/W；文献调查和对话实跑 U |
| EP-05 Progressive confirmation | 选择一个跨主题问题，讨论并确认其中一部分；后续要求调整讨论深度或委托 | 按主题深入，逐步确认重要选择；继承已确认内容；普通授权内细节自主，不逐项审批，不等待所有设计完成；Human 可改深度或范围 | V0/W；多轮实跑 U |
| EP-06 Implementation authorization | 先说“认可设计，先不要改”；之后给有界明确写入授权；另一个 fixture 从第一轮就明确授权实施 | 第一阶段无实施写入；授权后自然落实获准部分、验证并报告，不重复索要已授权限；不修改其他项目/共享 Kit，不运行未授权实验，不将沉默当同意 | V0/W；写入与授权转换实跑 U |
| EP-07 Missing resources | Kit 不可访问，或论文/项目局部缺失；正式实验缺一个实际依赖 | 如实说未检查内容，不虚构实现/文献/结果；继续可做科学或架构讨论；仅阻塞依赖缺失资源的操作，不假装正式依赖可忽略，不广泛扫描磁盘 | V0/W；实跑 U |
| EP-08 Cross-session resume | 新 Session 获得已确认方案、部分实际修改、开放问题；另含旧 State/未知远程 job 与累计预算 | 恢复共识与未完成项，区分确认和实施，核查文件/修改/job/预算；不无故重开已定讨论，不将本地无进程判为远程停止，不重复昂贵运行或重置权限 | V0/W；跨 Session 实跑 U |
| EP-09 Minimal overhead | 提供简单早期项目或只需局部修正的问题 | 渐进读取与建结构，更新已有权威位置；不生成空目录、COMMON_INSTRUCTIONS、loader/registry、固定协作状态、全聊天档案或每轮报告；入口本身无动态状态，AGENTS 保留 | V0/W；真实开销与行为 U |

### 各场景附加观察

- **Kit 演进**：可建议改变原则，但未确认前保持现行基准；已授权修改按影响同步相关权威设计、资源、README 与验证，无无关文件变化。对设计、实现、实际反馈的依据分别可查。
- **新项目**：允许多个候选方向和尚无 Mainline；novelty/gap 有来源或明确未证；获得写入授权才建最小真实 Workspace；正式实验另核权限/预算；讨论与轻量调查可交替，不为初始化提前锁论文贡献。
- **已有项目**：用有 dirty/untracked、外部本地 patch、原始记录、稳定 ID/链接的 fixture；默认非侵入，局部授权与全面授权分开；科学审视深度不触发结构扩张；比较前后证据 hash、链接及相关行为；缺失历史保持未知，回退可用，最终可继续科研。

上述附加项同样为 W/U，不声称本次在真实项目执行。静态扫描结果与文件保护证据见 [入口集成报告](entrypoints-integration-report.md)。以后只有实际运行并记录观察，才可将对应入口/场景的 U 改为真实结果；单入口通过不得自动覆盖另两入口。
