<p align="center">
  <img src="assets/banner.svg" alt="ctf-workflow-spec" width="100%">
</p>

# ctf-workflow-spec（简体中文文档）

开放的 **CTF 解题工作流 DAG 规范**（JSON Schema 2020-12 + 零依赖校验与并行波次调度引擎 + 执行轨迹一致性校验 + **18 套模板**）。

[English README](README.md) · [JSON Schema](schema/ctf-workflow.schema.json) · [路线图](ROADMAP.md) · [贡献指南](CONTRIBUTING.md)

## 核心能力

- **严格校验**：字段校验、重复节点、悬空边、自环、Kahn 环检测
- **并行波次规划（`plan`）**：自动分层输出可并行执行波次与关键路径深度
- **轨迹一致性核查（`verify-trace`）**：判断实际执行顺序是否违反前置依赖
- **多格式导出（`export`）**：原生导出 `Mermaid`、`Graphviz DOT` 与 `Markdown` 执行清单
- **18 套标准起步模板**：覆盖 Web / Pwn / Reverse / Crypto / Forensics / Mobile / Misc / AI Prompt 审计 / Web3

```bash
pip install -e .
ctf-wf validate templates/
ctf-wf plan templates/web-parallel-audit.json
ctf-wf export templates/web-parallel-audit.json --format markdown
```

## 开源许可

MIT
