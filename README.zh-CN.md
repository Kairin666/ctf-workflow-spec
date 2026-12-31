# ctf-workflow-spec（中文文档）

开放的 **CTF 解题工作流 DAG 规范**（JSON Schema 2020-12 + 零依赖环检测校验器 + Mermaid 导出器 + 12 套精简起步模板）。

[English README](README.md)

```bash
pip install -e .
ctf-wf validate templates/
ctf-wf export templates/pwn-stack-bof.json --format mermaid
```

覆盖 Web、Pwn、Reverse、Crypto、Forensics、Misc、Web3 共 12 套清晰、可复现、可导入任何 Agent 编排器或可视化画布的 DAG 模板。

## 开源许可

MIT
