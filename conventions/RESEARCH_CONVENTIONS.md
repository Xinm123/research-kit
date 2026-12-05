# Research conventions

按需参考；不是项目 Agent 的额外必读规则集。完整依据见 [现行设计规范](../docs/design/DESIGN.md)。

## 知识、证据与入口
Human 从项目 `RESEARCH.md` 理解研究；Agent 从项目 `AGENTS.md` 获取必要约定，按任务进入同一套知识。主页先概览，再充分解释科学问题、技术方案、观察、竞争性解释与局限；不以短小为由只留链接。七个逻辑模块是表达参考，不是七个空标题。

原始来源 → 观察 → 分析 → Finding → Claim 是论证关系，不要求五份文件。Run 是事实来源，CSV/图表是可重建视图。运行成功、证据有效、科学假设成立分别判断。保留负面结果，未知事实标未知，不能事后补造配置、引用或授权。

## 自主判断与科研规划
Anchor 变化由 Human 决定或依明确预授权；默认 Flexible Mainline，证据可在 Anchor/权限内改变假设、方法和 Roadmap，重要变化记录理由并汇报。轻量 Explore 先内嵌；值得独立持续研究再建立 Branch。Track 的 T01 等身份不随角色、路径、成熟度或执行者变动。

Milestone 的 M01 等身份关联科学问题和 Exit Criteria，可靠反驳也可使调查目标 Achieved；跑完任务或 Mission 结束不等于目标达成。保护正式评价协议，重大变化需相应授权。科研平行不要求多 Agent，冲突执行才需实际隔离。

## 授权、HITL 与恢复
Interactive、Delegated、Autoresearch 共享知识和状态。持续自主研究采用明确 Mission：目标、范围、科学/操作/资源权限、预算、成功和停止条件；可与单 Mission State 合并。Branch、新 Session、机器或模式切换均不扩权、不重置预算。

分别核算 Authorized、Consumed、Committed（在途预计剩余），Available = Authorized − Consumed − Committed。未知用量不能当零。文档不是预算硬限制或进程控制。等待 Human 只暂停依赖的工作，仍可继续独立、有价值且已授权活动；沉默不是批准。

恢复采用 Read → Verify → Reconcile → Reassess → Continue。核查必要授权、代码修改、真实 Job、产物与累计预算，优先接管而非重复启动。远程不可访问时状态 Unknown。State 保存 Last Known State，旧 Next Action 需重评；Owner 文字不能保证互斥。

## 持久化与结构
先用最小入口，按需增加主题 Note、Track、History、State。综合更新当前知识，History 压缩成研究时期与重要近期事件，避免按 Session 无限追加；原始证据与必要历史授权不随整理丢失。科学深度可以增长，常驻指令应保持少量且稳定。

Existing Project 默认保留合理结构、依赖和命令，整合已有指令。授权内渐进改进，全面重组须有明确授权、资产保护与验证/回退。`external/` 用于第三方代码，正式依赖记录来源、revision 和实际修改；Clone 默认忽略，不把它当文献或 Kit。

Kit 独立可选，不自动同步项目模板。迁移保留实际代码（含未提交修改）、配置、知识和必要产物；Git commit + dirty 标志不足以恢复 dirty 代码。数据/模型/工具的真实版本和环境按科学主张保存，不能仅凭一次成功宣称复现已验证。
