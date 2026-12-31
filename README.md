# ctf-workflow-spec

[![CI](https://github.com/Kairin666/ctf-workflow-spec/actions/workflows/ci.yml/badge.svg)](https://github.com/Kairin666/ctf-workflow-spec/actions/workflows/ci.yml)
[![JSON Schema: 2020-12](https://img.shields.io/badge/JSON%20Schema-2020--12-4f46e5.svg)](schema/ctf-workflow.schema.json)
[![Dependencies: None](https://img.shields.io/badge/dependencies-zero-2563eb.svg)](#quickstart)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

Open **JSON Schema**, zero-dependency **DAG validator** (cycle & dangling-edge detection), **Mermaid exporter**, and **12 starter workflow templates** for reproducible CTF problem solving across Web, Pwn, Reverse, Crypto, Forensics, Misc, and Web3.

[中文文档](README.zh-CN.md)

## Quickstart

```bash
pip install -e .

# Validate all 12 starter workflows
ctf-wf validate templates/

# Export a workflow DAG to Mermaid
ctf-wf export templates/web-sqli.json --format mermaid
```

## Included Starter Templates (12)

- **Web:** `web-sqli`, `web-ssti`, `web-ssrf`, `web-auth-jwt`
- **Pwn:** `pwn-stack-bof`, `pwn-heap-uaf`
- **Reverse:** `rev-elf-static`
- **Crypto:** `crypto-rsa-analysis`, `crypto-symmetric`
- **Forensics / Misc / Web3:** `forensics-pcap`, `misc-osint-verify`, `web3-contract-audit`

## License

MIT — see [LICENSE](LICENSE).
