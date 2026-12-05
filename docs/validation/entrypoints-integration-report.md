# Specification 10.6 — Entry document integration report

> 历史报告的公开副本。日期、测试和 Git 状态描述原阶段；机器路径已脱敏，hash 对应当时原件。见[公开说明](PUBLICATION.md)与[当前检查](release-check.md)。

2026-12-04（Asia/Shanghai）。本次按 Human 已有实施授权，实际集成三份协作入口及关联文档；不新增设计审批，不启动 I05/I06、额外功能、依赖或实验工具变更。

## 实际 Kit 与已有交付

真实根目录：`/redacted/kit/`。

从 Human 指向的 I01 目录定位，读取当前 README、DESIGN、九原则、Specification 10、相关结构/恢复规范、约定、已有 validation 文档和 Git 状态；核对相邻 I02–I04 交付说明与本地真实文件。当前 Kit 已有约定、六模板、两个示例、两个工具、三份测试和历史验证证据。没有将旧对话移交声明或设计中的“尚未实施”当成当前事实。I02–I04 的历史工具执行结果保留在 [原报告](implementation-report.md)；本次没有重跑或重新认证它们。

Kit 原本及本次结束时均不是 Git repository；`git status --short --branch` 返回 128。未 init、stage、commit、搬迁或另起并行 Kit。既有 78 个文件在编辑前保存隔离副本与 SHA-256 基准，作为本次改动边界；无法将无仓库状态称为 Git clean，也无法从此判断更早的未提交变化。

## 实际交付与权威位置

- [optimize-research-kit.md](../../entrypoints/optimize-research-kit.md)：Kit 四层、三范围、问题分类、设计演进、影响驱动同步与授权边界。
- [initialize-research-project.md](../../entrypoints/initialize-research-project.md)：科研优先、不同成熟度、文献与 novelty/gap 核查、候选方向与渐进初始化。
- [adopt-and-refactor-project.md](../../entrypoints/adopt-and-refactor-project.md)：理解科研/资产/执行、独立评估、三类意图、资产/科学语义保护、验证/回退和后续科研。
- [Specification 10.6.1–10.6.5](../design/specifications/10-research-kit.md#s10-6)：系统整合已确认语义。10.1–10.5 正文保留，局部增加组织树入口及历史语境说明；DESIGN、COVERAGE、SOURCES 增加必要导航、覆盖与来源说明。
- [根 README Getting Started](../../README.md#getting-started)：三种用法，各自有中文通用提示词和具体示例；资源位置示例明确为示例，不假定目标项目存在。
- [EP-01–09 验证场景](validation-scenarios.md#entrypoint-conversations)和 [增量验收](acceptance-criteria.md)：给出可观察标准与当前状态，无新增评测框架。

原有 AGENTS（模板及两个示例）、其他模板、工具、测试、示例、原始验证证据和历史实施报告保持字节不变。现有七份文档局部更新，未删除原文件。三份入口保持通用，不放当前进度、绝对机器路径或对历史聊天的依赖；`AGENTS.md` 的独立职责保留。

## 文档链接与路径检查

实际静态检查遍历 Kit Markdown：UTF-8 读取、围栏配对、相对文件链接及锚点存在性；另检查三入口没有机器绝对路径、共同指令/历史对话加载依赖。[机器结果](evidence/entrypoints/static-checks.json)记录精确计数、英文词数与入口 hash：optimize 916 词、initialize 1,039 词、adopt/refactor 1,180 词。检查不请求外部网页，不把存在的链接当作内容正确或远程可访问的证明。

## 独立上下文与设计一致性检查

W 文档语义走查：三入口均内置 Purpose、核心架构、渐进资源发现/缺失处理、场景特定分析和首次响应、主动独立批判性思考、主题讨论/重要确认/普通细节自主、设计与实施授权分离、Human 切换深度/委托、持久化与核查后恢复。未引入 COMMON_INSTRUCTIONS、loader/registry、新依赖、中央管理系统或固定协作状态文件。

场景重点分别与 10.6.2/3/4 对照；组织与恢复同 10.6.5 对照。英文词数是软参考，重构入口略长以覆盖资产和科学语义保护。这些是文本层面审查，不能证明 Fresh Agent 会按要求行动。

## 原资产保护、Git diff 与状态检查

实际 Kit 的 [编辑前](evidence/entrypoints/git-status-before.txt)与 [编辑后](evidence/entrypoints/git-status.txt) Git status 均记录。采用隔离 baseline 与实际 Kit 执行 `git diff --no-index --check`；[空白检查](evidence/entrypoints/diff-check.txt)无错误输出，返回 1 代表有差异，不表示仓库已有 Git 历史。保留既有标准 CSV 的 CRLF 行尾。另逐文件 SHA-256 对照确认仅七份已有文档改变、无删除，其他 71 个既有文件均未变；新增内容限三入口、本报告及本次静态证据。前后逐文件 hash 保存在 `evidence/entrypoints/existing-file-hashes.json`。

本次差异以文件路径及补丁可复查；修改前副本留在本次 workspace 的 `work/kit-before/`，不进入 Kit 常驻结构。交付归档和 standalone 入口是当前实际文件的导出，不是另一处维护根目录。没有更新或覆盖先前交付 ZIP。

## 未运行与未验证

真实 Fresh Agent、开放/聚焦多轮、主动讨论、逐步确认、授权转实施、资源缺失、跨 Session 恢复和长期低开销行为均 **U / 未运行、未验证**。本次未启动其他 Agent 或 Session，也没有运行真实项目重构、计算实验、付费 API/GPU、工具回归或远程 Job 操作。工具和测试未改，历史 21 tests 结果仅属于旧报告。

本次完成的是三入口实际文件与文档集成、V0 静态检查及 W 语义走查；不是完整 I05/I06、V2/V3 或 Research Validated。后续实际运行对话场景时应按入口分别记录结果，不以本次文字覆盖代替验证。
