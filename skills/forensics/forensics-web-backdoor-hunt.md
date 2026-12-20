---
id: forensics-web-backdoor-hunt
name: Web server backdoor and webshell hunt
description: "Hunt obfuscated webshells/backdoors across web roots and source trees using behavior, entropy, recency, file placement, and controlled static review."
category: forensics
triggers: ["webshell", "web backdoor", "backdoor hunt", "php shell", "jsp shell", "aspx shell", "web root", "obfuscated php", "uploaded shell"]
tools: ["python3"]
optional_tools: ["python3", "rg", "yara", "semgrep", "php", "strings"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 86
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [forensics-category-overview, challenge-bumblebee-c188c0]
references: [skill:forensics-category-overview, skill:challenge-bumblebee-c188c0]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_url: "https://github.com/trilwu/secskills"
source_license: "MIT"
---
# Web server backdoor and webshell hunt

Use when given a web root/archive/source tree and asked to locate the planted or
malicious backdoor (and any flag it protects).

## Workflow

1. **Triage the tree without executing code**: file types, timestamps/recency
   clusters, files in uploads/cache/media/temp that should not execute,
   filenames/extensions hiding PHP/JSP/ASPX/JS, anomalous sizes/entropy, long
   obfuscated lines, recently modified core files.
2. **Dangerous sinks as leads**: search for `eval`, `assert`, `system`, `exec`,
   `shell_exec`, `passthru`, `popen`, `proc_open`, `preg_replace /e`,
   `base64_decode`, `gzinflate`, `str_rot13`, `create_function`, `include` of
   request data, dynamic function calls, reflection, and encoded blobs. Confirm
   source-to-sink reachability instead of flagging every grep hit.
3. **Deobfuscate statically** or decode layers in an isolated script; track
   constants/keys, input parameters (`$_GET/$_POST/...`), auth gates, and
   command/file operations. Never run the shell on the host.
4. **Behavioral hints**: hidden parameter names, password gates, WAF evasion,
   exfil URLs, crypto/miner logic, file manager functions, persistence hooks,
   `.htaccess`/nginx rewrites, auto_prepend_file, cron/webserver config.
5. **Prove maliciousness** with decoded snippet and controlled sandbox request
   if needed; report path/hash/line, decode chain, and recovered flag/secret.

## Guardrails

Treat all web files as hostile; use isolated decoding/sandbox and preserve
originals for hashing.

## Research basis

- Source lead: https://github.com/trilwu/secskills (MIT)
- Distilled and adapted for CTF Hunter's tool and evidence model; no third-party scripts were copied or executed.

## Safe local triage

```python
import shutil
from pathlib import Path

target = Path(r"{attachment}")
terms = ["eval", "assert", "system(", "shell_exec", "passthru", "base64_decode", "gzinflate", "str_rot13", "request", "cmd", "whoami", "preg_replace"]
optional = ["python3", "rg", "yara", "semgrep", "php", "strings"]
data = target.read_bytes()[:2_000_000] if target.is_file() else b""
lower = data.lower()
text = lower.decode("utf-8", errors="ignore")
hits = [term for term in terms if term.lower().encode() in lower or term.lower() in text]
print("artifact:", target.name, "bytes:", len(data), "signal_hits:", hits)
print("available_helpers:", {name: bool(shutil.which(name)) for name in optional})
```
