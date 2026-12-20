---
id: gap-forensics-cloud-iam
name: Cloud IAM/audit reconstruction
description: Reconstruct AWS/Azure/GCP identity and audit events from logs.
category: forensics
triggers: [aws cloudtrail, azure, gcp, iam, audit]
tools: [strings, python3, curl]
artifacts: [.json, .log, .csv]
requires: [attachment]
auto: true
trusted: true
priority: 81
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [forensics-category-overview, challenge-windows-event-logs-fd7cff]
references: [skill:forensics-category-overview, skill:challenge-windows-event-logs-fd7cff]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# Cloud IAM / audit

## Steps

### 1. Parse audit events

```python
import json
from pathlib import Path
text = Path(r"{attachment}").read_text(errors="ignore")
for line in text.splitlines()[:200]:
    try:
        event = json.loads(line)
    except Exception:
        continue
    for key in ("eventName", "userIdentity", "sourceIPAddress", "requestParameters"):
        if key in event:
            print(key, str(event[key])[:300])
```

## Expected

An IAM identity, privilege change, secret access, or the flag.
