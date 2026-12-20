---
id: gap-forensics-email-forensics
name: Email and PST/EML forensics
description: Extract headers, attachments, and URLs from EML/PST/MBOX evidence.
category: forensics
triggers: [email, pst, eml, mbox, phishing]
tools: [strings, binwalk, grep, file]
artifacts: [.eml, .pst, .mbox, .msg]
requires: [attachment]
auto: true
trusted: true
priority: 83
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [forensics-category-overview, challenge-phishing-emails-4-3df9bd]
references: [skill:forensics-category-overview, skill:challenge-phishing-emails-4-3df9bd]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# Email forensics

## Steps

### 1. Identify and carve

```bash
file "{attachment}"
binwalk -e --run-as=root "{attachment}" -C "{workspace}" 2>/dev/null || true
strings -a "{attachment}" | grep -aiE 'From:|Subject:|http|flag\{|password' | head -120
```

### 2. Extract attachments

```bash
find "{workspace}" -type f -maxdepth 3 -printf '%p %s\n' 2>/dev/null | head -80
grep -RaoE 'flag\{[^}]+\}' "{workspace}" 2>/dev/null | head -20
```

## Expected

A phishing URL, attachment, credential, or flag in the message body.
