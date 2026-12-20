---
id: misc-owasp-llm-top10-audit
name: OWASP LLM Top 10 2025 audit checklist
description: "Apply the OWASP Top 10 for LLM Applications 2025 (LLM01-LLM10) to source, prompts, RAG data, agent tools, and model artifacts as a structured CTF audit and evidence matrix."
category: misc
triggers: ["llm top 10", "owasp llm", "llm01", "llm02", "llm03", "llm04", "llm05", "llm06", "llm07", "llm08", "llm09", "llm10", "genai security", "rag security", "vector store security"]
tools: ["python3"]
optional_tools: ["python3"]
artifacts: []
requires: []
auto: true
trusted: true
priority: 88
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [misc-category-overview, challenge-cap-9e6c7f]
references: [skill:misc-category-overview, skill:challenge-cap-9e6c7f]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_type: documentation
source_url: "https://genai.owasp.org/llm-top-10/"
source_license: "Reference-documentation"
---
# OWASP LLM Top 10 2025 audit checklist

Use when a CTF artifact contains an LLM app, prompt files, RAG/vector data, agent tools, model files, or an AI-related challenge description.

## Workflow

1. **Inventory the system.** Locate prompts/system messages, model endpoints, tool/function schemas, RAG chunks/embeddings, vector databases, fine-tuning data, dependencies/model files, and output consumers. Map data flow from untrusted input to model and downstream tools.
2. **Score the ten risks.** Check LLM01 prompt injection (direct/indirect), LLM02 sensitive information disclosure, LLM03 supply chain, LLM04 data/model poisoning, LLM05 improper output handling, LLM06 excessive agency, LLM07 system prompt leakage, LLM08 vector/embedding weaknesses, LLM09 misinformation, and LLM10 unbounded consumption. For each, record concrete file/line/endpoint evidence or mark not applicable.
3. **Prioritize CTF-reachable paths.** Follow trusted-content boundaries, tool permissions, cross-tenant retrieval filters, output-to-HTML/shell/SQL sinks, and secrets reachable from the model context. Prefer a reproducible prompt/tool trace over speculation.
4. **Test boundedly.** Use harmless canaries, local models, or supplied transcripts. Do not run denial-of-cost or resource-exhaustion tests against shared endpoints unless the challenge explicitly sandboxes them.
5. **Report.** Produce a matrix of LLM01-LLM10 with status, evidence, exploitability, and remediation. Attach the exact prompt/tool trace that proves any confirmed finding.

## Guardrails

No real-user data exfiltration, no unbounded token/API consumption, and no attacking third-party providers.

## Research basis

- Primary reference: https://genai.owasp.org/llm-top-10/ and https://genai.owasp.org/resource/owasp-top-10-for-llm-applications-2025/
- Original workflow synthesis; no third-party code or extended text copied.

## Safe readiness probe

```python
risks = [
    "LLM01 prompt injection", "LLM02 sensitive information disclosure",
    "LLM03 supply chain", "LLM04 data/model poisoning",
    "LLM05 improper output handling", "LLM06 excessive agency",
    "LLM07 system prompt leakage", "LLM08 vector/embedding weaknesses",
    "LLM09 misinformation", "LLM10 unbounded consumption",
]
print("audit_matrix:", risks)
print("evidence_required: file/line, endpoint, prompt or tool trace, controlled canary")
```
