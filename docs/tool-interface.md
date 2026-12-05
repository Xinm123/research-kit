# Minimal tool interface — schema v1

**可选工具。** 项目可沿用已有实验记录方式，无需使用 Kit 工具或读取本文。选择使用时，在 Kit 根目录运行（Python 3.10+）：

```sh
python3 tools/record_run.py --project PATH --purpose TEXT -- PROGRAM ARG ...
python3 tools/collect_results.py --project PATH
```

实验程序可向 `RESEARCH_RUN_DIR` 输出 `metrics.json` 和实际配置 `resolved-config.json`。项目按研究需要保存可恢复代码及必要版本信息；缺失如实说明，运行记录不代表复现已经验证。

其他参数见各工具的 `--help`。

<details>
<summary>详细参考：参数、格式、状态与限制</summary>

本文说明两个可选工具的实际接口；设计职责见 [实验记录规范](design/specifications/05-evidence-and-experiments.md#s05-3) 与 [工具规范](design/specifications/10-research-kit.md#s10-3)。

## 依赖与执行
Python 3.10+ 标准库；实际测试环境见 [验证报告](validation/implementation-report.md)。两个脚本独立，不需要安装 Kit 包、PyYAML 或统一 CLI。`run.yaml` 写成 JSON-compatible YAML 1.2，普通 YAML 阅读器可读，工具仅解析 JSON 对象，不支持任意 YAML 语法。手动记录按 [模板](../templates/run.yaml) 适配，未知字段用 null，保留来源限制。

`record_run.py --project PATH --purpose TEXT [--config FILE] [--run-id ID] [--runs-dir DIR] [--track T01] [--mission MS-001] [--milestone M01] [--code-ref REF] [--artifact FILE ...] -- PROGRAM ARG ...`

Child cwd 是明确的 project；runs-dir 默认 project/experiments/runs，也可绝对路径。ID 默认 UTC 时间 + UUID，mkdir 原子排他，显式 ID 已存在立即拒绝。Shell 不参与，argv 原样传入；需要 shell 语义时显式传 `sh -c '...'`，记录的是这组实际 argv。工具不自行激活虚拟环境，PROGRAM 决定子程序解释器。

工具只向继承环境额外提供 `RESEARCH_RUN_DIR`（fresh 绝对输出路径）；不记录环境变量、用户名、hostname 或凭证。程序应在此目录输出 `metrics.json`、`resolved-config.json`、产物；后两者若缺失明确 available=false。只采集本次目录内容，避免旧项目 metrics 混入新 Run。

## 原始记录与真实条件
- `schema_version/run_id/purpose/context`：身份和调用者提供的科研目的；不验证目的的科学真实性。
- `command/project/run_dir`：实际 argv 和位置；日期 ISO 8601 UTC。
- `execution`：running → succeeded/failed/interrupted/launch_failed/recorder_error；exit_code 为真实子程序返回值，信号在 POSIX 子进程返回值为负数；启动失败无退出码。脚本成功返回 0，普通失败传递 1–125，其他错误 125，信号 128+signal。
- `started.json`：启动快照，后续不重写。`run.yaml`：最近事实，开始和结束各一次同文件系统临时写入+fsync+原子替换。实际起始时间包含采集/启动开销，不冒充 GPU kernel 时间。只在全新目录写入；不覆盖旧 Run。SIGINT/SIGTERM 转发进程组，3 秒宽限后强制终止原进程组内仍活跃的进程，即使直接子进程已退出；主动创建新会话/进程组的后代不在此范围内。Windows 仅终止直接子进程，不承诺进程树清理。SIGKILL/断电不能被捕获，可能留下 running；汇总会要求核查，不自动改成 failed。不是远程 Scheduler、后台 Job manager 或 checkpoint resume 工具。
- `git/git_after`：采集前后 Git revision、dirty、status/diff hash。未提交/未跟踪文件及外部依赖没有自动快照，hash 不能恢复内容；不默认抓补丁以免带入敏感数据。dirty 时必须另外保存可恢复代码，`--code-ref` 仅是调用者未验证引用。无 commit 或非 Git 项目字段为 null，不能宣称正式复现已具备。
- `config.input`：显式非敏感输入配置的本次快照及 hash；不假装为最终参数。`config.resolved`：科研程序导出的实际合并配置文件引用/hash，记录器无法独立验证黑盒程序是否如实完整导出。
- `environment`：记录器 Python/OS/CPU 等有限事实；子程序包环境、GPU、数据/模型 revision、协议和资源消耗未自动获得时保持未知。记录器文件 hash 保留工具来源，不等于完整依赖环境。
- `metrics/artifacts`：文件是否存在和 hash；不自动判断数值或科学质量。日志保存在 stdout.log/stderr.log。
- `validation.evidence_validity` 默认 unreviewed，独立于 execution；scientific_outcome 默认为 null。不自动断言可比、有效或复现已验证。后续科研复核用带来源的分析/更正说明，保留原始记录，不静默改指标。

命令、日志和显式配置可能含敏感内容：用环境或既有凭证机制向子程序传秘密，不放在 argv/采集文件；工具不会自动脱敏任意输出。只执行可信本地程序，输出目录是文件约定而非沙箱。原子替换减少半写记录，不保证磁盘灾难或恶意并发写入防护。

## 汇总
`collect_results.py --project PATH [--runs-dir DIR] [--output FILE.csv] [--metric KEY ...] [--status STATUS ...]`

递归读取 runs-dir 下 run.yaml 和各 Run 的 metrics 引用（无引用则同目录 metrics.json），默认写 project/experiments/results.csv。指标引用路径相对 run.yaml；记录器自身产物使用相对路径，迁移更方便。旧绝对路径仍按其原值解析，缺失不偷偷找其他文件。显式 `available=false` 的引用报告 `metrics_not_captured`，显式 null/无效可用性报告 `metrics_capture_unverified`；即使后来补入文件也不采纳。缺少 available 字段的旧引用仍兼容。有记录 hash 时不匹配会排除该 metrics 并报告。事后分析结果应另存带来源的派生记录，不修改原 Run 的采集事实。CSV 可覆盖重建，但不允许输出到 raw runs 内；.csv 后缀必需。不要手工将其他证据文件指定为 CSV 输出。

默认保留全部状态，每个来源一行；重复 ID 不择一覆盖，两行均标 duplicate_run_id。无效记录也留下 source 与诊断行。默认指标为实际文件顶层 key 的并集；--metric 显式选择。仅接受有限数字（不含 bool），嵌套/字符串/null/缺失不当零。原始值不改写，不计算均值、胜者或科学可比性。缺失/无效字段、hash 不符和重复 ID 进入 issues 与 stderr。--status 筛选输出行，但全体来源诊断仍生效，以免筛选隐藏坏记录。

返回码：0 无数据诊断；1 CSV 已生成但存在缺失/无效等问题（包括零来源），需查看 issues；2 用法或写入错误。正常 failed Run 本身不会自动造成汇总错误，缺失指标等才产生诊断。输出包含绝对 source 定位，跨机器后重新生成即可。CSV 是派生视图，非公平比较或科学结论。参考 [可执行示例](../examples/experimental-project/README.md)。

</details>
