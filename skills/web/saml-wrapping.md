---
id: gap-web-saml-wrapping
name: SAML signature wrapping
description: Test SAML assertion wrapping, signature placement, and XXE.
category: web
triggers: [saml, signature wrapping, assertion, xxe]
tools: [python3, curl]
artifacts: [.xml, .html]
requires: [attachment]
auto: true
trusted: true
priority: 82
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [web-category-overview, challenge-hackpark-73195d]
references: [skill:web-category-overview, skill:challenge-hackpark-73195d]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
optional_tools: [lxml]
---
# SAML wrapping

## Steps

### 1. Decode and inspect the assertion

```python
import base64, re, urllib.parse
from pathlib import Path
text = Path(r"{attachment}").read_text(errors="ignore")
for value in re.findall(r'name="SAMLResponse" value="([^"]+)"', text):
    xml = base64.b64decode(urllib.parse.unquote(value))
    print(xml.decode("utf-8", "replace")[:6000])
```

### 2. Test wrapping/XXE variants

```bash
grep -aoE '<(ds:)?Signature|<Assertion|DOCTYPE|ENTITY' "{attachment}" | sort | uniq -c
```

## Expected

A valid signature over one assertion while a modified assertion is consumed.
