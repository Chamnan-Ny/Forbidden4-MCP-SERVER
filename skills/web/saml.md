---
id: gap-web-saml
name: SAML response analysis
description: Decode SAML responses and test signature/assertion handling.
category: web
triggers: [saml, assertion, xml signature, sso]
tools: [python3, curl]
artifacts: []
requires: [target]
auto: true
trusted: true
priority: 82
network: true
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
# SAML

## Steps

### 1. Fetch and decode a SAML response

```python
import base64
import re
import urllib.parse
import urllib.request
from lxml import etree

target = "{target}"
body = urllib.request.urlopen(target, timeout=10).read().decode("utf-8", "ignore")
values = re.findall(r'name="SAMLResponse" value="([^"]+)"', body)
for value in values[:2]:
    xml = base64.b64decode(urllib.parse.unquote(value))
    print(xml[:4000].decode("utf-8", "replace"))
    root = etree.fromstring(xml)
    print("signature", bool(root.xpath("//*[local-name()='Signature']")))
    print("assertion", bool(root.xpath("//*[local-name()='Assertion']")))
```

## Expected

An unsigned/modifiable assertion or attributes containing the flag.
