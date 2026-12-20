---
id: misc-auditing-mcp-tool-security
name: Auditing MCP servers and tool integrations
description: "Audit Model Context Protocol servers and tool definitions for tool poisoning, schema abuse, scope overreach, injection through results, SSRF, and auth/secret leakage."
category: misc
triggers: ["mcp server", "model context protocol", "tool poisoning", "tool definition", "mcp audit", "agent tools", "mcp security"]
tools: ["python3"]
optional_tools: ["python3"]
artifacts: []
requires: []
auto: true
trusted: true
priority: 87
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [misc-category-overview, challenge-1080-pentesting-socks-670c35]
references: [skill:misc-category-overview, skill:challenge-1080-pentesting-socks-670c35]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_url: "https://github.com/trilwu/secskills"
source_license: "MIT"
---
# Auditing MCP servers and tool integrations

Use when reviewing an MCP server, tool schema bundle, or agent integration for
security risk and hidden instruction channels.

## Workflow

1. **Inventory surface**: transport/auth model, tools/resources/prompts,
   schemas/descriptions, input validation, side effects, filesystem/network
   scopes, credential use, logging, and trust boundaries between servers.
2. **Tool-definition review**: hidden instructions in descriptions, ambiguous
   parameters that invite injection, path/URL/command args without validation,
   over-broad default scopes, destructive actions lacking confirmation, output
   fields that can inject instructions back into the agent, and cross-server
   tool-name shadowing.
3. **Input/output attacks**: path traversal/symlink/archive extraction, command
   injection, SSRF, SQL/NoSQL injection, prompt injection embedded in resource
   content/tool result, oversized output/context exhaustion, error-message
   secret leakage.
4. **Authorization/secrets**: token handling/storage, per-tool authz, confused
   deputy across users, environment secret exposure, log/telemetry leakage,
   update/rug-pull trust, server spoofing.
5. **Test in local sandbox**: verify findings with a crafted JSON-RPC call or
   client trace and a canary; record tool name/arguments/response evidence.
6. **Report** severity, exploitability, fix (allowlist args, scoped creds,
   output encoding/trust labels, human confirmation).

## Guardrails

Do not attack third-party public MCP servers; use supplied/local code and test
accounts only.

## Research basis

- Source lead: https://github.com/trilwu/secskills (MIT)
- Distilled and adapted for CTF Hunter's tool and evidence model; no third-party scripts were copied or executed.

## Skill readiness check

```python
import hashlib
import shutil

optional = ["python3"]
print("stage_workflow_ready:", hashlib.sha256(b"misc-auditing-mcp-tool-security").hexdigest()[:12])
print("available_helpers:", {name: bool(shutil.which(name)) for name in optional})
```
