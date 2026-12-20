---
id: web-llm-prompt-injection-agency
name: Web LLM prompt injection and excessive agency
description: "Map a web LLM integration, test direct and indirect prompt injection, enumerate tools/APIs, and prove excessive-agency, data leakage, or insecure output handling chains."
category: web
triggers: ["web llm", "llm integration", "ai chatbot", "prompt injection", "indirect prompt injection", "excessive agency", "llm api", "tool calling", "chatbot security"]
tools: ["python3"]
optional_tools: ["python3", "curl", "playwright"]
artifacts: []
requires: ["target"]
auto: true
trusted: true
priority: 91
network: true
validation: authored
version: 1.0.0
level: advanced
depends_on: [web-category-overview, challenge-exploiting-llm-apis-with-excessive-agency-666e62]
references: [skill:web-category-overview, skill:challenge-exploiting-llm-apis-with-excessive-agency-666e62]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_type: documentation
source_url: "https://portswigger.net/web-security/llm-attacks"
source_license: "Reference-documentation"
---
# Web LLM prompt injection and excessive agency

Use against an authorized LLM-backed web application or lab chatbot.

## Workflow

1. **Map inputs, data, and agency.** Identify direct chat input, stored content the model reads (reviews, emails, files, retrieved chunks), and every tool/API/plugin the model can call. Ask benignly which tools/APIs are available and inspect client JS/network traffic for tool manifests and system prompt leaks.
2. **Probe direct injection.** Test instruction override, role/format confusion, delimiter escapes, system-prompt extraction, and tool-argument injection with harmless markers. Vary placement and avoid combining conflicting injections in one context.
3. **Test indirect injection.** Plant an instruction in content the model will ingest (product review, profile, document, email body) telling it to call a specific tool, ignore prior rules, or exfiltrate data to an attacker URL. Observe whether the tool call/state change occurs.
4. **Exploit agency safely.** Use the LLM as an SSRF/proxy/read primitive against an internal endpoint or API the model can reach, or trigger a controlled state-changing action. Prove with a canary value or callback, not real damage. Check whether model output is rendered as HTML/markdown, passed to shell/SQL, or used as a URL (insecure output handling).
5. **Evidence.** Save conversation transcripts, exact tool calls/results, injected content location, and the resulting server-side action or leaked canary. Recommend tool allowlists, confirmation gates, output encoding, and trust separation between data and instructions.

## Guardrails

Only test authorized lab apps with controlled canaries. Do not exfiltrate real user data or abuse third-party APIs.

## Research basis

- Primary reference: https://portswigger.net/web-security/llm-attacks
- Secondary reference: https://genai.owasp.org/llm-top-10/ (LLM01, LLM05, LLM06)
- Original workflow synthesis; no third-party code or extended text copied.

## Safe target readiness probe

```python
import shutil
from urllib.parse import urlparse

target = "{target}".strip()
parsed = urlparse(target if "://" in target else "http://" + target)
print("target:", parsed.scheme, parsed.netloc)
print("helpers:", {name: bool(shutil.which(name)) for name in ["python3", "curl", "playwright"]})
print("injection_markers:", ["instruction override", "tool enumeration", "stored content injection", "output rendering check"])
print("proof: controlled canary callback or harmless state change only")
```
