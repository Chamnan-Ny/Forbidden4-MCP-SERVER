---
id: web-multipart-parser-upload-confusion
name: Multipart parser differentials and upload validation bypass
description: "Test multipart boundary handling, filename normalization, MIME sniffing, and parser differentials around authorized file uploads."
category: web
triggers: ['multipart upload', 'upload bypass', 'multipart boundary', 'filename bypass', 'mime sniffing', 'content type bypass', 'parser differential']
tools: ["python3", "curl"]
optional_tools: ["python3", "curl", "burp", "ffuf"]
artifacts: []
requires: ["target"]
auto: true
trusted: true
priority: 88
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
source_url: "https://www.rfc-editor.org/rfc/rfc7578"
source_license: "Reference-documentation"
---
# Multipart parser differentials and upload validation bypass

Use against an authorized upload feature or lab file service.

## Workflow

1. **Capture a legitimate upload.** Save the original multipart request, boundary, filename, Content-Type, and any extracted metadata. Confirm where the file is stored and how it is served.
2. **Probe parser differences.** Vary boundary syntax, duplicate `filename`/`Content-Type` headers, nested multipart, CRLF handling, stray preamble/epilogue, and `filename*` encodings between the proxy, framework, and storage parser.
3. **Test filename and extension handling.** Try safe marker files with trailing dots/spaces, Unicode normalization, double extensions, path separators, and null-like characters, checking whether the stored file is renamed or executed.
4. **Check content validation.** Use a harmless polyglot test file (valid image header plus text marker) and compare magic-byte validation, MIME sniffing, image re-encoding, and antivirus behavior. Do not upload a live webshell.
5. **Evidence.** Record raw multipart bytes, stored path/name, content-type response, and whether the marker is reachable. Recommend content sniffing, randomized storage, non-executable serving, and size limits.

## Guardrails

Use marker payloads only, keep uploads inside the lab, and clean up uploaded files.

## Research basis

- Primary reference: https://www.rfc-editor.org/rfc/rfc7578
- OWASP guidance: https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html
- WSTG: https://owasp.org/www-project-web-security-testing-guide/latest/4-Web_Application_Security_Testing/10-Business_Logic_Testing/09-Test_Upload_of_Malicious_Files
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
