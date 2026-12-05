# 预算受限的 agent context selection

> **全部科研叙事、数字与决策为虚构设计走查，不是真实实验。** 实际 toy 工具测试只检验文件记录/汇总，不验证本页方法、机制或科学价值。

## Dashboard

Anchor：固定 context token 与模型调用预算下，研究任务状态是否帮助选择互补证据，边界限定多步信息整合任务。当前 Mainline T02 / Provisional / Active。虚构反例推翻了“语义相关性足够”的强假设，但尚不能证明状态选择更好。

Idea 与机制分析正在修订；文献只列待核查问题，没有虚构引用；实验设计已拟定而真实实验未开展；图表只允许描述教学数据；论文贡献尚未建立。当前聚焦 M02 的混杂排除。模拟 MS-001 是 Active，详情见 [State](.agent/STATE.md)；所列预算并非本次执行授权或实际资源计量。

**Attention required（模拟）**：是否允许扩展到长时程任务？建议先完成当前边界内的负面案例分析，再申请新评价范围。等待仅阻塞扩展评价，当前错误分类仍可继续。正式协议 v1 不静默改变。

## Scientific & Technical Mainline

T01 曾以 top-k relevance 选择历史片段。教学失败案例设定为：排名最高的两片都重复目标描述，早期的单位约束被挤出，最终动作违反约束。这是构造的反例，不是对真实 agent 的普遍性观察。

T02 的工作假设是：未解决约束表示 z_t 可改善互补证据选择。候选目标是 max Σr(q,c_i) + λ coverage(S,z_t) − μ redundancy(S)，约束总 token ≤ B。coverage 若利用未来答案会泄漏；状态提取本身也消耗 token/调用，因此必须计入总预算。λ、μ 是尚待研究的设计参数，不是已调好的最优值。

检索遗漏、模型利用失败、片段长度变化和额外推理预算都是竞争解释。合理验证应保持模型/任务划分/总预算与协议一致，分开检索必要事实召回和最终任务正确性，并记录状态抽取失败。候选贡献是识别互补性机制及适用边界，当前没有可对外提出的效能 Claim。

## Roadmap

| 目标 | 状态 | Exit Criteria、现有进展与 Gap |
|---|---|---|
| M01 检查 relevance 足够的强假设 | Achieved（仅虚构案例内） | 教学反例已足以否定“所有情况下足够”，不支持真实分布结论；不要求新方法胜出 |
| M02 区分状态信息与额外预算效应 | In Progress | 需要预定义控制、完整配置、多个任务边界及不确定性分析；当前只有 [评价设计](configs/evaluation.json)，无真实数据 |
| M03 确定泛化边界 | Planned | 依赖 M02；长时程扩展须相应授权，尚无证据 |

M01 调查完成与 T01 方法失败可同时成立。若反例分类有误则重开 M01。不得为了得到 Achieved 降低 M02 标准。科学目标及当前标准以本表为权威，不在 State 复制完整计划。

## Findings & Analysis

教学数据在 [负面证据 Note](research/notes/complementarity.md)：构造 10 个情节，T01 找到必要约束 6 个，T02 找到 8 个；其中 2 个 T02 即使包含必要信息仍输出错误。这里只能演示检索与利用指标分离；样本人工构造且非独立随机样本，不作显著性检验、总体效能或科学公平比较。

机制解释：覆盖目标可能避免同义重复，但也可能只是多了一次状态推理。若匹配总调用预算后差异消失，应保留负面结论并停止效率 Claim。若必要信息召回提升但任务表现不变，则研究瓶颈可能是 utilization，不能继续只调检索。科学判断与原始 [教学 source](research/notes/fictional-observations.json) 分开，工具 smoke 结果不引用为这些数字的来源。

## Explore & Branch

T02 从 Explore 升为 Branch，再成为 Provisional Mainline；身份与 [Track 文档](research/tracks/T02-state-coverage.md) 路径不变。T01 / Branch / Under Revision / Paused，保留 relevance 基线与失败条件。轻量 Explore“约束过期检测”暂内嵌：新指令覆盖旧约束时，覆盖选择可能反而保留过期事实；尚不值得建新文件。

共享评价设计和知识，代码需要冲突隔离时才建立 Worktree。科研 Branch 不等于 Git branch；此示例没有多 Agent 或并发 runtime。

## Open Questions & Next Steps

优先研究 coverage 是否依赖答案标注，其次是预算匹配控制和利用失败；这些比继续堆结果更有信息价值。模拟 Human 希望宣称“普遍改善”，当前证据不足，应明确提出异议并保留其决定研究投入的权利。请求长时程评价尚未批准；可先在授权边界内整理负面机制与实验设计。

Interactive 讨论、Delegated 错误分类与 Autoresearch Mission 均直接更新本页/Note/Run，不维护单独知识库或 MODE 文件。写作草稿若声称普遍改善，会暴露 M03 证据缺口，应反向收缩 Claim 或提出科学验证需求。

## Resources

[History](research/HISTORY.md) 记录为何改变路线；[主题分析](research/notes/complementarity.md) 保存失败条件；[State](.agent/STATE.md) 提供模拟授权与恢复；[README](README.md) 提供真实 toy 测试命令及工具数据边界。
