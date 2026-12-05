# Experimental project example

科研叙事均虚构，从 [RESEARCH.md](RESEARCH.md) 阅读。真实执行的只是下面的 toy 文件测试：没有 LLM、GPU、API、网络或真实科研数据。fictional-observations 是教学源，不能与 experiments/runs 的真实工具测试混作科学证据。

在 Kit 根目录使用 Python 3.10+（无需第三方依赖）：

```sh
python3 tools/record_run.py --help
python3 tools/collect_results.py --help
python3 tools/record_run.py --project examples/experimental-project --purpose tool-smoke-success --artifact fixture.txt -- python3 scripts/toy_experiment.py --label 'literal $HOME; no expansion'
python3 tools/record_run.py --project examples/experimental-project --purpose tool-smoke-failure --artifact fixture.txt -- python3 scripts/toy_experiment.py --fail
python3 tools/collect_results.py --project examples/experimental-project --metric fixture_count --metric fixture_sum
```

失败命令应返回 7，汇总正常返回 0 并保留 succeeded 与 failed 两种状态；两者 evidence_validity 都为 unreviewed。默认 ID 每次独立生成，不复用；实际 Run 目录由记录器打印。输入参数原样传递，`$HOME` 不展开。此时创建的 experiments/results.csv 只是 fixture 视图。提交/同步记录前检查日志内容；大型 artifacts/cache 按 .gitignore 排除，轻量记录保留。

为避免污染本示例/用户科研证据，本次交付验收的真实 smoke 在系统临时目录副本运行，命令与来源 hash 保留在 [实施报告](../../docs/validation/implementation-report.md)。本目录未放入虚构的 run.yaml，也未把教学数字伪装成执行结果。

接管先读 [AGENTS](AGENTS.md)、当前科学问题和 [State](.agent/STATE.md)，再按任务核实代码、Job、产物与预算。移除 Kit 后这些科研材料依旧可读；要重跑依赖 Kit 的记录工具则恢复其真实文件 hash/版本。跨机器实际环境恢复与无人值守未验证。
