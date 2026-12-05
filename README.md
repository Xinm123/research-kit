# Research Kit

给人和 AI Agent 共用的轻量科研工作区：用项目文件保存科学理解、决策和实验依据，让下一次协作有据可查。

**v0.1 experimental** · Python 3.10+ · 仅标准库 · 无需安装包

## 能做什么

- **开始或接入研究**：三份协作入口支持新项目、已有项目和 Kit 自身改进。
- **保存可继续的理解**：`RESEARCH.md` 记录问题、方法、证据与下一步；精简的 `AGENTS.md` 提供工作约定。需要恢复时再增加 State。
- **记录与汇总实验**：可选脚本保存命令、日志、退出状态、配置和文件 hash，并从 Run 重建 CSV。

Kit 按需使用，项目知识和授权保留在项目内。模板实例化后不会随 Kit 更新而被覆盖，也不要求重排已有项目。

<a id="getting-started"></a>
## 开始使用

选择一份入口交给能读取本地文件的 Agent，并替换提示词里的路径。先提供研究意图，不必预填完整研究计划；Agent 使用你偏好的交流语言。

| 场景 | 入口 |
|---|---|
| 开启新科研项目 | [initialize-research-project.md](entrypoints/initialize-research-project.md) |
| 接入与改善已有项目 | [adopt-and-refactor-project.md](entrypoints/adopt-and-refactor-project.md) |
| 改进 Research Kit | [optimize-research-kit.md](entrypoints/optimize-research-kit.md) |

**新项目**

```text
请读取 <Kit目录>/entrypoints/initialize-research-project.md。
我想研究 <研究兴趣或问题>，拟建项目在 <项目目录或稍后确定>。
先分析问题、相关工作和候选方向，与我讨论最值得验证的假设。
```

**已有项目**

```text
请读取 <Kit目录>/entrypoints/adopt-and-refactor-project.md。
已有项目在 <项目目录>，我想改善 <具体问题>。
先检查实际科研材料、代码和证据，再讨论必要的改进。
```

**Kit 改进**

```text
请读取 <Kit目录>/entrypoints/optimize-research-kit.md。
Kit 在 <Kit目录>，请检查 <具体问题>，提出有依据的轻量改进建议。
```

这些提示词从分析与讨论开始；需要落地时说明允许修改的范围和资源预算。已有明确授权继续有效。续接工作时提供项目位置和未完成事项，不必重新初始化。

从[最小示例](examples/minimal-project/RESEARCH.md)查看早期项目的实际写法，从[实验型示例](examples/experimental-project/README.md)查看记录工具。示例科学内容均为虚构，不是研究结论。

## 可选实验工具

从 Kit 根目录运行（`<项目目录>` 必须已存在）：

```sh
python3 tools/record_run.py --project <项目目录> --purpose "验证假设" -- python3 scripts/experiment.py
python3 tools/collect_results.py --project <项目目录>
```

子程序在项目目录中运行，可向 `RESEARCH_RUN_DIR` 写入 `metrics.json` 和 `resolved-config.json`。记录保存在 `experiments/runs/`，汇总写入 `experiments/results.csv`；每次运行使用独立 ID。完整命令、诊断和退出码见[工具接口](docs/tool-interface.md)。

工具记录不代表科学证据有效或完整复现。日志、命令及显式配置不会自动脱敏，公开前需检查。记录器只处理本地执行；POSIX 中断会清理原进程组，主动脱离该组的进程和远程 Job 需要各自的管理方式。

## 验证与边界

```sh
python3 -m unittest discover -s tests -v
```

当前本机通过 24 个测试，包括忽略中断信号的孙进程、事后补入指标、成功/失败记录和 CSV 重建。CI 已配置 Linux、macOS、Windows 检查，远程结果以实际工作流为准。

**真实科研收益、跨会话恢复和长期维护成本尚未验证。** 本版本适合试用；没有无人值守执行器、预算硬限制或远程调度服务。本次修复与轻量试用步骤见[发布检查记录](docs/validation/release-check.md)。

## 按需参考

- [科研约定](conventions/RESEARCH_CONVENTIONS.md)、[AGENTS 模板](templates/AGENTS.md)与[RESEARCH 模板](templates/RESEARCH.md)
- [设计索引](docs/design/DESIGN.md)：维护 Kit 时查阅，日常使用无需全量读取
- [历史验证](docs/validation/implementation-report.md)、[入口集成](docs/validation/entrypoints-integration-report.md)与[I01 归档](docs/archive/i01-delivery.md)
- [公开副本与历史 hash 说明](docs/validation/PUBLICATION.md)

许可证：[MIT](LICENSE)。
