# I02–I04 implementation report

> 历史报告的公开副本。日期、测试和 Git 状态描述原阶段；机器路径已脱敏，hash 对应当时原件。见[公开说明](PUBLICATION.md)与[当前检查](release-check.md)。

2026-12-04（Asia/Shanghai）。本次按用户授权完成到 I04，未启动 I05/I06。完整 I01 已实际读取：DESIGN、PRINCIPLES、11 specs、原 README 及四份审查附件；原对话工具亦读取，返回有限历史不作为更早完整对话已恢复的证明。

## 实际位置与整合

实际 Kit：`/redacted/kit/`。保持实际目录名，避免在第二个 chat 目录平行重建、移动或改写权威 I01。

17 份 `docs/design/` 原文件逐字节 SHA-256 保持不变；根 README 仅在前面增加现行导航，原 15 行正文完整保留为历史快照。原 I01 ZIP 和 work 资料未修改。[完整性清单](evidence/i01-integrity.json)。

## I02 — Core Research Kit

完成精炼 Conventions 和六个模板（含隐藏 .gitignore）、独立 Kit README 与根 .gitignore。AGENTS 只含必要工作约定和真实入口，不复述九条、不强制加载完整规范。RESEARCH 给七个逻辑模块及科学/技术表达指导，示例展示可合并结构；State 按需、无空目录要求。

Python 标准库，无第三方依赖或包安装。I01 未冻结 schema/CLI，因此实现细节在 [tool-interface](../tool-interface.md) 单独说明。没有额外建统一 CLI、Skills、框架、数据库、runtime extensions 或中央配置同步。

## I03 — Examples & walkthroughs

minimal-project 恰为四文件，有尚未确定的科研问题和竞争解释；experimental-project 包含技术假设、负面证据、稳定 Track、科学 Roadmap、主题分析、History、模拟 Contract/State、评价计划和独立 toy 程序。

[场景走查](validation-scenarios.md) 覆盖初始化、Existing adoption、授权重构、Adaptive Mainline、Explore/Branch、共享科研知识、HITL、累计/在途预算及 Handoff；A–I、CV-01–12 与 [AC-01–18/Principles](acceptance-criteria.md) 明确区分 W、实际组件执行与 U。

虚构科研情节及其数字不作真实科学验证。真实工具测试数据单独保存在本验证 evidence 目录，不放入示例科研 Run，也不宣称 toy 验证了上下文选择方法。

## I04 — Record & collect tools

两个独立脚本和 --help 可用。记录器默认 UTC+UUID ID、原子排他目录；argv 不经 shell；实际开始/结束/退出码/信号可查；started.json 保留启动快照，run.yaml 只补全执行事实，原始其他 Run 不覆盖。stdout/stderr 作为原始日志保存。

input-config 快照与 child-exported resolved-config 分开；Git 前后 revision/dirty/hash、有限环境和工具 hash 被捕获。dirty 仅提示代码不可仅凭 commit 恢复，不自动抓可能含敏感信息的补丁；可显式提供未验证 code_ref。数据/模型/协议/GPU/API 用量、完整依赖或黑盒配置未取得时不虚构。不抓环境变量或凭据；调用者仍应避免将秘密写入 argv/显式配置/日志。

汇总读取实际 run.yaml/metrics.json 来源，重复 ID 全部保留并诊断，缺失/无效不填零，保留失败状态，验证已有 metrics hash，拒绝覆盖 raw 目录或引用源，临时写入+原子替换 CSV。CSV 无科学比较或自动有效性判断；运行成功与 evidence_validity 独立。

## 自动化测试检查

在实际 Kit 根目录可重跑：

```sh
python3 -m unittest discover -s tests -v
```

**实际最终结果：21 tests，全部 OK，0 failures / 0 errors。** 实际主机为 macOS arm64、Python 3.15.0；工具目标支持 Python 3.10+，其他 Python/OS 版本本次未执行。原始 [unittest.log](evidence/unittest.log) 保存真实输出/耗时。

覆盖成功、失败、启动失败、SIGINT/SIGTERM、SIGKILL last-known、ID 并发分配/显式冲突、literal argv、input/resolved 分离、Git clean/dirty/非仓库、环境秘密不被记录、重复 ID、无效 JSON/字段/时间、NaN/重复键、缺失指标不当零、状态筛选、hash 不符、CSV 重建和 source 不变。另有临时四文件实例化、非侵入式 fixture 接入与明确范围内可回退重构检查。

首轮 17 tests 中一项测试因 macOS /var→/private/var 路径别名断言失败；测试用 resolved path 修正，随后扩大到完整 21 tests 并全通过。此为测试断言修正，未用失败结果冒充通过。

## 端到端 smoke 检查

真实执行在系统临时目录复制的 experimental-project 中进行，无模型/API/GPU。详细 argv、时间、工具/程序 hash 和每条返回码在 [execution.json](evidence/tool-smoke/execution.json)，原始运行/汇总副本在 [smoke evidence](evidence/tool-smoke/README.md)。临时项目随后清理，记录保留原临时路径，不宣称路径仍在线。

| 实际步骤 | 返回码 | 观察 |
|---|---|---|
| record_run → toy success | 0 | succeeded，exit_code=0 |
| record_run → toy --fail | 7 | failed，exit_code=7 |
| collect_results 两次 | 0 / 0 | 两行均保留，CSV 字节一致 |

两 Run 均 evidence_validity=unreviewed；固定指标 fixture_count=3 / fixture_sum=6 仅代表测试程序确实写文件。汇总前后全部原始记录 hash 一致。保存的 input config 为虚构评价计划，而 resolved config 为 toy 实际参数，二者没有混为科研生效配置。

## 文档、路径和可执行命令检查

检查 Markdown 相对文件链接/锚点、围栏、真实导航、UTF-8、模板 JSON、示例数值源与工具 schema 一致性，以及 --help/文档命令的实际端到端对应。机械统计见 [workspace-audit.json](evidence/workspace-audit.json)。路径链接不依赖联网，未检查外部网页可用性。

RESEARCH.md 保留实质科学理解而非链接清单；轻量模板不自动变成规则集。示例不放伪造 run.yaml；运行命令会创建真实 Run，工具 smoke 已在临时副本实际执行。

## I02–I04 验收检查

交付清单、工具实现、必要单元/集成测试、真实成功/失败 smoke、文档场景走查均完成，见 [acceptance-criteria](acceptance-criteria.md)。I02/I03/I04 在本次授权范围内完成。V1 本地确定性工具/文件操作已执行；I03 科研协作内容为 W。不能据此将完整 V2/V3 系统验收项标为通过。

## Git diff / status 检查

实际 Kit 目录不是 Git repository，git status 返回 128；没有初始化、stage 或 commit，保留用户原版本控制状态。采用隔离的 baseline/current 副本执行 `git diff --no-index --stat` 和 `--check`。[stat](evidence/git-diff-stat.txt)、[whitespace check](evidence/git-diff-check.txt)、[status](evidence/git-status.txt) 保存结果；--check 返回 1（no-index 检测到新增/修改，未输出空白错误；标准 CSV 的 CRLF 行尾通过 cr-at-eol 配置保留）。I01 原文件保护另用上述 hash 对照，不以“无仓库”假装无差异。

## 主要取舍与未验证范围

标准库优先：run.yaml 是 JSON-compatible YAML 1.2 子集，任意 YAML 不支持并明确报错。程序实际 resolved config 须由科研程序导出，记录器不猜黑盒默认值。自动环境采集有限，完整环境/模型/数据恢复由科学任务明确；dirty 代码需另存实际修改。原始事实与科学判断分开，错误/缺失可见而非追求无诊断的漂亮汇总。

本地信号控制不是远程 Job 管理，SIGKILL/断电可能保留 running 供后续核查；不是预算硬限制、checkpoint resume 或 Mission 互斥服务。原子替换减小半写风险，不承诺灾难恢复。只执行可信本地子程序，目录约定不提供沙箱；任意程序输出的秘密不能靠通用工具自动识别。

无阻塞遗留在 I02–I04 约定范围内。真实研究质量、Human 阅读/接管体验、长期知识压缩/维护成本、跨 Session/Agent/Harness/机器实际恢复、远程 Job、完整科研复现、无人值守、硬预算、多执行者协调仍未验证。本次停止于 I04。
