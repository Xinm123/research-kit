# Real tool smoke evidence

这些文件是实际执行的验收 fixture 副本，不是科研数据。执行于系统临时项目，成功/失败返回 0/7，汇总返回 0；命令、时间、工具 hash 和检查在 [execution.json](execution.json)。

临时项目已自动移除。本公开副本的 run.yaml、started.json 和 CSV 中的机器路径已替换为 `/redacted/` 占位符，不可直接执行；处理范围和历史 hash 见[公开说明](../../PUBLICATION.md)。本目录内相对 metrics/artifact 引用仍可读。要重建副本视图，将 --project 指向本目录，输出新的 results.csv；不要改原始运行记录。

输入的 evaluation.json 是虚构科研计划，仅检查输入快照与 child-exported resolved-config 分离；toy 真实配置和固定 fixture 指标没有 LLM、模型、数据集或科学结论。
