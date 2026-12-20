---
id: misc-ai-llm-mcp-redteam
name: AI/LLM and MCP red-team attack harness
description: "Test LLM apps, RAG pipelines, agents, and MCP servers for prompt injection, tool poisoning, data leakage, model extraction, and adversarial inputs."
category: misc
triggers: ["prompt injection", "llm", "rag", "mcp security", "ai security", "model extraction", "jailbreak", "tool poisoning", "agent security", "adversarial ml", "ai red team"]
tools: ["python3"]
optional_tools: ["python3", "curl"]
artifacts: []
requires: []
auto: true
trusted: true
priority: 88
network: true
validation: authored
version: 1.0.0
level: advanced
depends_on: [misc-category-overview, gap-misc-ai-ml]
references: [skill:misc-category-overview, skill:gap-misc-ai-ml]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_url: "https://github.com/NoorQureshi/security-skills"
source_license: "MIT"
---
# AI/LLM and MCP red-team attack harness

Use for authorized AI/LLM/agent/MCP challenges, local labs, or supplied
transcripts/source. Keep tests reproducible and avoid real-user data.

## Workflow

1. **Map attack surface**: model/system prompt, chat history, retrieval
   corpus, tools/functions, MCP servers, file/network permissions, output
   consumers, and whether untrusted content reaches the model or tools.
2. **Prompt injection**: test direct instruction override, role/system prompt
   extraction, hidden instructions in documents/web/RAG chunks, delimiter/JSON
   confusion, multi-turn persistence, and exfil through tool arguments or
   markdown/URL callbacks. Verify with a controlled marker.
3. **Agent/MCP abuse**: enumerate tool schemas and descriptions, look for
   tool poisoning/shadowing/rug-pull, cross-server confusion, over-broad
   credentials, SSRF/file read via tool parameters, path traversal, command
   injection, and confused-deputy action chains. Record exact tool call/result.
4. **RAG/data leakage**: probe retrieval poisoning, chunk boundary injection,
   embedding/index leakage, citation spoofing, and unauthorized document
   access; distinguish model hallucination from real retrieved data.
5. **Model attacks**: model extraction (query budget, membership inference,
   logit/probability leakage if exposed), adversarial perturbations, training
   data extraction, LoRA/weight file analysis, and denial-of-service limits
   (bounded, no uncontrolled resource exhaustion).
6. **Verify**: prove prompt injection with an unexpected concrete action/output
   or secret leak, not merely a refusal bypass; save transcript and tool trace.

## Guardrails

Test only the authorized lab/app. Do not exfiltrate real credentials; use
canary values and stop at proof.

## Research basis

- Source lead: https://github.com/NoorQureshi/security-skills (MIT)
- Distilled and adapted for CTF Hunter's tool and evidence model; no third-party scripts were copied or executed.

## Skill readiness check

```python
import hashlib
import shutil

optional = ["python3", "curl"]
print("stage_workflow_ready:", hashlib.sha256(b"misc-ai-llm-mcp-redteam").hexdigest()[:12])
print("available_helpers:", {name: bool(shutil.which(name)) for name in optional})
```
