# Specification 09 — Project Structure

> 已确认设计整合，包含 Existing Projects 与 `external/` 的后续修订。以下结构是参考，不是本次初始化结果。

[整体设计](../DESIGN.md) · [来源 S09](../SOURCES.md#s09) · [Kit](10-research-kit.md)

<a id="s09-1"></a>
## 09.1 Minimal Project Structure

采用 **Two Core Interfaces + Minimal Initialization + Progressive Expansion**。最小逻辑核心是 `RESEARCH.md` 和 `AGENTS.md`，可支持 Idea、科学讨论、初步文献与方向探索，不要求成熟 Mainline、实验代码或活跃 Mission。

实际新项目推荐四文件并使用 Git：

```text
research-project/
├── RESEARCH.md     # Human-first 科研入口
├── AGENTS.md       # Thin 工作约定与导航
├── README.md       # 项目介绍、运行与复现入口
└── .gitignore      # 使用 Git 时的临时/大型/敏感文件排除
```

两个核心入口与四文件推荐并不矛盾。`README.md` 早期可极简，不重复科学正文；`.gitignore` 随实际工具与产物完善。七个科研逻辑模块不要求生成七个空标题；初始内容只表达真实科学意图、已有认识、未确定事项与近期问题。

Notes、History、Decisions、Tracks、Literature、代码、Configs、Runs、Figures、Paper、State、环境定义等出现需求时创建；不创建无用途空目录、`.gitkeep` 或为了架构完整的管理文件。科研可很深入，管理结构仍保持最小。

Existing Projects 默认保留合理结构；Minimal/Standard 是组织能力参考，不要求存量项目重新初始化或转换依赖管理工具。

<a id="s09-2"></a>
## 09.2 Standard Project Structure

采用 **Responsibility-oriented Structure + Stable Interfaces + Shared Research Assets**，按资产职责组织，不按五阶段建五套目录。

```text
research-project/
├── RESEARCH.md
├── AGENTS.md
├── README.md
├── .gitignore
├── research/                 # 按需科学知识与规划
│   ├── HISTORY.md
│   ├── ROADMAP.md             # 独立 Roadmap 仅在需要时
│   ├── notes/
│   ├── tracks/
│   └── decisions/             # 复杂重要决策才需要
├── literature/               # 文献来源、笔记、references.bib 等
├── external/                 # 外部参考项目/官方实现/Baseline 仓库
├── src/                      # 本项目原创/适配的科研实现
├── configs/                  # 科学与实验配置
├── scripts/                  # 执行、分析与项目特定自动化
├── tests/                    # 代码/实验正确性检查，按需
├── data/                     # 数据入口；大型数据可位于外部
├── experiments/
│   ├── runs/                 # 独立 Run Records 与必要轻量证据
│   └── results.csv           # 可重建汇总视图
├── assets/                   # Tables & Figures、相关产物
├── paper/                    # 稿件与正式科学表达
├── .agent/
│   └── STATE.md              # 有执行/恢复需求时才创建
├── pyproject.toml            # 实际使用 Python 项目管理时
├── uv.lock                   # 实际选择 uv 时
└── justfile                  # 重复命令确有封装价值时
```

这是一幅成熟项目可能形成的参考结构，不是所有文件均必需；不绑定 Python、uv、just 或特定 Harness。已有 `models/`、`evaluation/`、`requirements.txt` 等合理组织可以继续使用。大型产物、外部依赖和本地运行配置可通过引用访问，逻辑 Workspace 不要求全部物理位于仓库。

### `external/`：External References, Isolated Code, Traceable Dependencies

`external/` 存外部完整仓库、官方实现、第三方 Baseline 与参考代码；`literature/` 存论文与引用；`src/` 存本项目实现；对外部方法的分析进入 Notes；运行其方法产生的事实进入 Run Records。四者相互关联，不应混为一类。

Reference 和 Baseline 默认保持外部代码原样。Adaptation 可保留 Patch、使用独立 Fork，或在遵循来源许可的条件下整合必要实现到 `src/`；不强制所有项目同一策略。

| 管理方式 | 使用条件 |
|---|---|
| Clone + Git Ignore（默认） | 普通外部参考，不把完整 Clone 纳入主仓库 |
| Git Submodule | 需要长期依赖特定外部代码版本 |
| Independent Fork | 持续修改外部实现 |
| Vendoring | 确需第三方代码进入本项目，保留来源与必要信息 |

可在按需的 `external/README.md` 保存 Repository、Revision、Purpose 和必要修改信息；实际参与实验的代码在 Run 中记录真实 Commit、配置与 Patch/Fork。只保存 URL 或项目名不足以追溯正式实验。

能重新获取的仓库按 Commit 恢复，不必完整迁移；远程可能失效或有不可替代本地修改时保留可靠 Fork/快照。支持项目外共享仓库，不要求多项目重复 Clone。默认忽略外部 Clone、保留轻量来源说明；若选 Submodule/Vendoring 则调整相应忽略策略。I01 不生成实际忽略文件或克隆仓库。

`external/` 属具体项目科学依赖；Research Kit 属跨项目通用资源，两者不互代，也不默认增加外部项目 Registry/管理器。

<a id="s09-3"></a>
## 09.3 Progressive Expansion & Optional Components

采用 **Demand-driven Expansion + Reversible Organization + Minimal Infrastructure**。按实际主题深度、独立维护/执行/Handoff 需求与阅读成本，从 Embedded → Standalone Document → Directory 渐进发展。拆分不以统一字数或对象数量自动触发。

拆分后保留 Human 入口的实质理解、当前结果和导航，避免主页变为链接清单；每项信息权威位置唯一，不双写完整内容。复杂性消退时允许合并、缩减或清理无效结构。

逻辑归档默认：保留路径与重要身份，标记不再活跃并移出当前阅读重点。物理归档仅在实际组织价值足够时进行，维护链接和证据。归档不等于抹除原始事实或失败经验。

原生工具和轻量脚本优先，数据库、RAG、知识图谱、Orchestrator、专用跟踪平台等不默认引入。Skills 可为零，不要求覆盖科研阶段。科学知识深化与管理系统膨胀分别判断，不能用“研究复杂”自动证明需要更多管理组件。

Agent 可在已有授权内管理低风险组织调整。涉及重要接口、运行语义、证据、资源或不可逆影响，适用相关授权；全面重构需明确授权。结构维护融入日常科研，不独立生成持续 Assessment 流程。

<a id="s09-4"></a>
## 09.4 File Naming, IDs & Conventions

采用 **Semantic Naming + Minimal Stable IDs + Lightweight References**。以下是新项目推荐，不要求存量项目无价值改名：

| 对象 | 推荐约定 |
|---|---|
| 稳定入口/核心文档 | `RESEARCH.md`、`AGENTS.md`、`README.md`、`HISTORY.md`、`STATE.md` 等 UPPERCASE |
| 科学主题文档 | 语义化 kebab-case，不强制 Note ID/Frontmatter |
| Python 代码 | snake_case，实际工具链自定 |
| Track | `T01` |
| Milestone / Sub-milestone | `M01` / `M01.1` |
| Mission | `MS-001` |
| Run | `RUN-001`，并发时使用独立生成且唯一的标识 |
| 文献 | 一致的 BibTeX Citation Key；来源版本可定位 |
| 外部项目 | Repository + Revision + Purpose，必要时修改记录 |
| 日期/时间 | ISO 8601；涉及跨机器时间时表达明确时区 |

有独立生命周期与追溯需求才需稳定 ID。名称、排序、角色、状态、物理路径变化不改变身份；科学目标实质替换保留替代关系，旧 ID 不复用。Findings/Claims/Decisions 可按需编号，不建立全对象强制注册。

优先相对 Markdown 链接 + 稳定 ID，外部资产使用可定位版本；文件移动维护引用。Git 优先保存工程版本，评价协议、数据、模型、外部方法和正式科学工具依赖显式可追溯。元数据和 Schema 仅在机器处理或科学价值需要时引入，不规定复杂 Commit 前缀或中央 Registry。

<a id="s09-5"></a>
## 09.5 Project Initialization & Existing Project Adoption

采用 **Intent-driven Initialization + Knowledge-aware Adoption + Authorized Refactoring**。Human 尽可能只需表达科学意图、已有材料与必要约束；Agent 结合上下文恢复信息，仅询问无法推断且影响研究的缺失，不要求固定问卷或成熟假设。

新项目以最小真实内容建立入口，说明已知、未知、当前问题和近期探索；不为了填模板预造贡献。初始化完成的标准是有条件继续科学工作，而不是目录齐全。原生 Agent 能力优先，不默认专用初始化 CLI。

Existing Project 先理解现有代码、说明、文献、实验、图表/稿件、科学笔记和工作规则，继承已有资产与科研认知，再选择接入策略：

| Adoption Mode | 默认权限与处理 |
|---|---|
| Non-invasive Adoption（默认） | 保留现有结构、依赖、命令与实验方式；补充/整合必要科研入口 |
| Incremental Refactoring | 在已有授权内主动局部优化，按科研收益改善配置、记录、知识与复现 |
| Full Restructuring | Human 确认或明确预授权后系统重组；可涉及目录、代码、实验、知识与环境 |

已有 `AGENTS.md`、`README.md` 或规范优先整合，不直接覆盖。历史知识渐进恢复；重要历史实验选择性补足追溯，缺失 Provenance 明确说明，不能事后猜造完整记录。不强迫一次性整理全部旧资产。

Agent 主动识别结构问题并提出实际收益与影响，无需默认独立评估报告。授权全面重构时保护重要知识、原始证据、历史引用、实验语义、活跃任务与未提交修改，并具备合理验证和回退能力；不为符合推荐树进行无意义搬迁。

## 验收与限制

未来分别验证从零项目、成熟合理项目的非侵入式接入、局部优化与授权全面重构。核查外部版本恢复、链接、执行命令和实验语义是否保持。I01 不实际初始化项目、不重构真实代码、不创建模板和外部仓库；推荐结构未通过真实项目接入测试。
