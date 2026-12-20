---
id: web-sqli-lfi-upload-deser-rce
name: SQLi/LFI/upload/deserialization to RCE chains
description: "Combine SQL injection, local file inclusion, upload bypass, and deserialization primitives into documented RCE chains."
category: web
triggers: ["sqli", "sql injection", "sqlmap", "lfi", "path traversal", "file inclusion", "file upload", "upload bypass", "deserialization", "phar", "pickle", "ysoserial"]
tools: ["python3"]
optional_tools: ["sqlmap", "ffuf", "curl", "python3", "php", "ysoserial", "ysoserial.net", "phpggc"]
artifacts: []
requires: ["target"]
auto: true
trusted: true
priority: 88
network: true
validation: authored
version: 1.0.0
level: advanced
depends_on: [web-category-overview, gap-web-lfi-probe]
references: [skill:web-category-overview, skill:gap-web-lfi-probe]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_url: "https://github.com/DsokeyyV/web-vuln-skills"
source_license: "MIT"
---
# SQLi/LFI/upload/deserialization to RCE chains

Use when an initial file/database injection must be escalated to code
execution or full data access.

## Workflow

1. **Confirm and characterize** the entry point: SQLi (error/boolean/time/
   union/OOB; DBMS/version/privileges), LFI/path traversal (base dir, wrappers,
   null/encoding filters), upload (extension/MIME/magic/path), or deserialization
   (language, magic method, classpath/gadget availability).
2. **Escalation branches**:
   - SQLi -> file read/write (`LOAD_FILE`, `INTO OUTFILE`, log poisoning/UDF,
     PostgreSQL `COPY PROGRAM` if superuser, MSSQL `xp_cmdshell`)
   - LFI -> source disclosure, session/log poisoning, PHP filters/wrappers,
     `/proc/self/environ`, SSH key/credential read, chained upload inclusion
   - Upload -> parser/handler confusion, path normalization, archive extraction
     traversal, config/template overwrite, web shell execution
   - Deserialization -> read source/config to identify classes, build gadget
     chain from reachable libraries, test `PHAR`/`pickle`/Java/`.NET` paths
3. **Use exact versions and source**: derive payloads from application code and
   installed library versions; avoid blind spraying.
4. **Get a proof primitive**: command output or controlled file read/write,
   then read flag/config. Record full request/response and chain order.
5. **Branch on failures**: if WAF blocks payload, switch encoding/parser
   differential (see bypass skill); if SQL privileges are limited, pivot to
   file read or another user; if upload is stored, locate the serving path and
   handler mapping.

## Evidence

Store the confirmed primitive at each hop, exact payloads, and resulting
command/file artifact hash. Do not claim RCE from a bare error message.

## Research basis

- Source lead: https://github.com/DsokeyyV/web-vuln-skills (MIT)
- Distilled and adapted for CTF Hunter's tool and evidence model; no third-party scripts were copied or executed.

## Scope check

```python
import shutil

target = "{target}"
optional = ["sqlmap", "ffuf", "curl", "python3", "php", "ysoserial", "ysoserial.net", "phpggc"]
print("target:", target)
print("available_helpers:", {name: bool(shutil.which(name)) for name in optional})
```
