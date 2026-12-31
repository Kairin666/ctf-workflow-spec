<p align="center">
  <img src="assets/banner.svg" alt="ctf-workflow-spec banner" width="100%">
</p>

<p align="center">
  <a href="https://github.com/Kairin666/ctf-workflow-spec/actions/workflows/ci.yml"><img src="https://github.com/Kairin666/ctf-workflow-spec/actions/workflows/ci.yml/badge.svg" alt="CI"></a>
  <a href="https://github.com/Kairin666/ctf-workflow-spec/releases/tag/v0.3.0"><img src="https://img.shields.io/badge/release-v0.3.0-1d4ed8.svg" alt="Release"></a>
  <img src="https://img.shields.io/badge/JSON%20Schema-2020--12-4f46e5.svg" alt="JSON Schema">
  <img src="https://img.shields.io/badge/templates-18%20DAGs-0d9488.svg" alt="Templates">
  <img src="https://img.shields.io/badge/dependencies-zero-16a34a.svg" alt="Zero Deps">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-slate.svg" alt="MIT"></a>
</p>

<p align="center">
  <b>Open JSON Schema, DAG wave scheduler, execution trace conformance verifier, and 18 starter CTF solving workflows.</b><br>
  <a href="README.zh-CN.md">简体中文</a> · <a href="schema/ctf-workflow.schema.json">JSON Schema</a> · <a href="ROADMAP.md">Roadmap</a> · <a href="CONTRIBUTING.md">Contributing</a>
</p>

---

## Why This Exists

Most CTF solving agents and security playbooks encode workflows inside ad-hoc Markdown prompts. That makes it impossible to **validate dependencies, detect cycles, schedule parallel steps, export diagrams, or verify whether an agent actually followed the plan**.

`ctf-workflow-spec` defines a clean **Draft 2020-12 JSON Schema** for reproducible CTF DAGs, ships a zero-dependency **validation + Kahn wave scheduling + trace conformance engine**, and includes **18 ready-to-use workflows** across Web, Pwn, Reverse, Crypto, Forensics, Mobile, Misc, and Web3.

## Example Parallel DAG (`templates/web-parallel-audit.json`)

```mermaid
flowchart LR
    n1["Map Routes & Attack Surface (recon)"]
    n2a["Run Semgrep OWASP 2025 Scan (static)"]
    n2b["Audit Auth & Session Config (static)"]
    n2c["Probe Headers & SSRF Surface (dynamic)"]
    n3["Correlate Static + Dynamic Candidates (verify)"]
    n4["Confirm Minimal PoC & Regression Fix (exploit)"]
    n5["Archive Reproducible Report (report)"]
    n1 --> n2a & n2b & n2c
    n2a & n2b & n2c --> n3
    n3 --> n4 --> n5
```

## Quickstart

```bash
pip install -e .

# 1. Validate all 18 starter DAG templates (schema, duplicates, dangling edges, cycles)
ctf-wf validate templates/

# 2. Compute parallel execution waves & critical path depth
ctf-wf plan templates/web-parallel-audit.json

# 3. Verify whether an observed execution order respected every prerequisite edge
ctf-wf verify-trace templates/web-parallel-audit.json "n1,n2a,n2b,n2c,n3,n4,n5"

# 4. Export to Mermaid, Graphviz DOT, or Markdown execution checklist
ctf-wf export templates/web-parallel-audit.json --format mermaid
ctf-wf export templates/web-parallel-audit.json --format dot
ctf-wf export templates/web-parallel-audit.json --format markdown
```

## Real Example Output (`ctf-wf plan`)

```json
{
  "id": "web-parallel-audit",
  "critical_path_waves": 5,
  "waves": [
    ["n1"],
    ["n2a", "n2b", "n2c"],
    ["n3"],
    ["n4"],
    ["n5"]
  ]
}
```

## All 18 Included Workflow Templates

| Domain | Templates |
| :--- | :--- |
| **Web (5)** | `web-sqli`, `web-ssti`, `web-ssrf`, `web-auth-jwt`, `web-parallel-audit` *(parallel fan-out)* |
| **Pwn (2)** | `pwn-stack-bof`, `pwn-heap-uaf` |
| **Reverse (3)** | `rev-elf-static`, `rev-windows-pe`, `iot-firmware-audit` *(parallel fan-out)* |
| **Crypto (2)** | `crypto-rsa-analysis`, `crypto-symmetric` |
| **Forensics (2)** | `forensics-pcap`, `forensics-memory-dump` *(parallel fan-out)* |
| **Mobile (1)** | `android-apk-triage` *(parallel fan-out)* |
| **Misc / AI (2)** | `misc-osint-verify`, `ai-prompt-audit` *(parallel fan-out)* |
| **Web3 (1)** | `web3-contract-audit` |

## Part of the Open Security & Agent Tooling Suite

**[trace-boundary-eval](https://github.com/Kairin666/trace-boundary-eval)** · **[ctf-compose-hardener](https://github.com/Kairin666/ctf-compose-hardener)** · **[sbom-license-gate](https://github.com/Kairin666/sbom-license-gate)** · **[ctf-workflow-spec](https://github.com/Kairin666/ctf-workflow-spec)** · **[semgrep-ctf-owasp2025](https://github.com/Kairin666/semgrep-ctf-owasp2025)** · **[redacted-secret-fixtures](https://github.com/Kairin666/redacted-secret-fixtures)**

## License

MIT — see [LICENSE](LICENSE).
