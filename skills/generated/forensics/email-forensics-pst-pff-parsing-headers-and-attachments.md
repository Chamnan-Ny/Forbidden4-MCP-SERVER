---
id: email-forensics-pst-pff-parsing-headers-and-attachments
name: Email forensics — PST/PFF parsing, headers, and attachments
description: An email-forensics workflow for PST/OST/MSG/PFF stores: preserve the mailbox, parse messages/folders/attachments with libpff/pffexport/readpst, analyze Received/SPF/DKIM/DMARC headers, recover deleted mail, and correlate with network/endpoint evidence.
category: forensics
triggers: [pst, ost, pff, email headers, spf, dkim, phishing, email, forensics, parsing]
tools: []
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 50
network: false
validation: imported
source_playbook: forensics-tech-email-forensics-pst-pff-parsing-headers-and-attachments-51542aeb
source_type: technique
version: 1.0.0
level: technique
depends_on: [forensics-category-overview]
references: [skill:forensics-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
optional_tools: [libpff, pffexport, readpst, Outlook]
---
# Email forensics — PST/PFF parsing, headers, and attachments

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `forensics-tech-email-forensics-pst-pff-parsing-headers-and-attachments-51542aeb.json` (`TECH-4C2B5E36E86E170A`)
**Source validation:** `imported`

## When to use

- PST
- OST
- PFF
- email headers
- SPF
- DKIM
- phishing

## Steps

### 1. Identify the mail store

Determine whether the evidence is PST, OST, MSG, MBOX, or a raw PFF export. Acquire it with hashes and preserve metadata.

**Expected:** The mail store and provenance.

### 2. Parse messages and folders

Use libpff/pffexport, readpst, or Outlook to export messages, folders, headers, and attachments.

```bash
pffexport -m all mailbox.pst
```

**Expected:** Exported messages and attachments.

### 3. Analyze headers and authentication

Inspect Received chains, Message-ID, SPF/DKIM/DMARC results, Reply-To, and originating IPs to establish authenticity and path.

**Expected:** A header-origin assessment.

### 4. Recover attachments and deleted mail

Hash attachments, extract URLs, and carve deleted messages/fragments. Check for double extensions and encoded payloads.

**Expected:** Attachment/URL evidence.

### 5. Timeline and correlate

Build a message timeline and correlate with network logs, user activity, and endpoint artifacts.

**Expected:** A corroborated email narrative.

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
