---
id: web-php-filter-chain-lfi-rce
name: PHP stream filter chains and LFI-to-RCE reconstruction
description: "Diagnose PHP include/file-read endpoints and build safe, local php://filter chains for source disclosure or controlled code execution in an authorized lab."
category: web
triggers: ['php filter chain', 'lfi to rce', 'php://filter', 'local file inclusion', 'php stream wrapper', 'include endpoint', 'file read to rce']
tools: ["python3", "curl"]
optional_tools: ["python3", "curl", "burp", "ffuf"]
artifacts: []
requires: ["target"]
auto: true
trusted: true
priority: 91
network: true
validation: authored
version: 1.0.0
level: advanced
depends_on: [web-category-overview, web-sqli-lfi-upload-deser-rce]
references: [skill:web-category-overview, skill:web-sqli-lfi-upload-deser-rce]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_type: documentation
source_url: "https://www.php.net/manual/en/wrappers.php.php"
source_license: "Reference-documentation"
---
# PHP stream filter chains and LFI-to-RCE reconstruction

Use against an authorized PHP application with a suspected include or file-read sink.

## Workflow

1. **Confirm the sink and prefix.** Test path traversal and wrapper behavior (`php://filter`, `data://`, `expect://`) with harmless reads. Check whether the application prepends/appends extensions and which base directory it resolves.
2. **Disclose source first.** Use base64 conversion filters to read an allow-listed local PHP file without executing it. Recover controller logic, include paths, and secrets; do not read unrelated host files.
3. **Construct a bounded filter chain.** Only in a lab, chain conversion filters to synthesize a controlled PHP payload from an existing file, keeping chain length within request limits. Verify the generated local stream first before sending through the vulnerable parameter.
4. **Prove controlled execution.** Use a benign marker/callback or local file read as proof; avoid destructive commands. Record the exact wrapper URL, chain, response, and server log evidence.
5. **Remediation.** Recommend allow-listed file resolution, removing wrapper access, `open_basedir`, and disabling dangerous wrappers/includes.

## Guardrails

Work only on challenge or lab hosts. Do not target production PHP apps or read sensitive host files beyond the authorized artifact.

## Research basis

- Primary reference: https://www.php.net/manual/en/wrappers.php.php
- Testing guide: https://owasp.org/www-project-web-security-testing-guide/latest/4-Web_Application_Security_Testing/07-Input_Validation_Testing/11.1-Testing_for_Local_File_Inclusion
- PHP security: https://www.php.net/manual/en/security.php
- Original workflow synthesis; no third-party code or extended text copied.

## Safe target readiness probe

```python
import shutil
from urllib.parse import urlparse

target = "{target}".strip()
parsed = urlparse(target if "://" in target else "http://" + target)
print("target:", parsed.scheme, parsed.netloc, parsed.path)
print("helpers:", {name: bool(shutil.which(name)) for name in ["python3", "curl"]})
print("scope_check:", "authorized target only; use lab accounts and controlled callbacks")
```
