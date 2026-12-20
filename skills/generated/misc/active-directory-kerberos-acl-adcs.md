---
id: active-directory-kerberos-acl-adcs
name: Active Directory — Kerberos, ACL, ADCS
description: Kerberoasting, AS-REP, ACL abuse, ADCS ESC1-13, delegation, and domain takeover.
category: misc
triggers: [active directory, kerberoasting, adcs, acl, active, directory, kerberos]
tools: []
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 50
network: false
validation: imported
source_playbook: gap-active-directory-kerberos-acl-adcs
source_type: technique
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
optional_tools: [BloodHound, Impacket, Certipy]
---
# Active Directory — Kerberos, ACL, ADCS

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `gap-active-directory-kerberos-acl-adcs.json` (`TECH-CE305FC47CA70936`)
**Source validation:** `imported`

## When to use

- Active Directory
- Kerberoasting
- ADCS
- ACL

## Steps

### 1. Enumerate

Collect users, groups, ACLs, SPNs, certificates, and delegation.

```bash
bloodhound-python -u user -p pass -d domain -dc dc
```

**Expected:** An AD attack graph.

### 2. Find a path

Identify Kerberoastable/AS-REP users, ACL edges, ADCS templates, and delegation.

**Expected:** A privilege path.

### 3. Exploit

Request/roast tickets, abuse ACLs, or enroll a vulnerable certificate.

**Expected:** Credential/privilege escalation.

### 4. Domain admin

Use the obtained access to reach DA and read the flag.

**Expected:** Flag.

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
