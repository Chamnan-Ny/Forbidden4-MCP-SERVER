---
id: challenge-external-forest-domain-one-way-outbound-7d2d8d
name: External Forest Domain - One-Way (Outbound)
description: A security vulnerability exists when a trust relationship is established between two domains, identified here as domain A and domain B, where domain B extends its trust to domain A. In this setup, a special account is created in domain A for domain B, which plays a crucial role in the authentication process between the two domains. This account, associated with domain B, is utilized for encrypting tickets for accessing services across the domains. The critical aspect to understand here is that the password and hash of this special account can be extracted from a Domain Controller in domain A u
category: misc
triggers: [external forest domain - one-way outbound, encoding, unknown, external, forest, domain, one-way, outbound]
tools: []
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: shishirsub10-hacktricks-4d463c6e122c
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# External Forest Domain - One-Way (Outbound)

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-4d463c6e122c.json` (`TECH-EEEFEBA312C4C75D`)
**Source validation:** `imported`

## When to use

- External Forest Domain - One-Way (Outbound)
- encoding
- Unknown

## Steps

### 1. Trust Account Attack

A security vulnerability exists when a trust relationship is established between two domains, identified here as domain A and domain B, where domain B extends its trust to domain A. In this setup, a special account is created in domain A for domain B, which plays a crucial role in the authentication process between the two domains. This account, associated with domain B, is utilized for encrypting tickets for accessing services across the domains. The critical aspect to understand here is that t

```bash
Invoke-Mimikatz -Command '"lsadump::trust /patch"' -ComputerName dc.my.domain.local
```

**Expected:** revealing the credentials of EXT$ in root.

### 2. Trust Account Attack (command 2)

A security vulnerability exists when a trust relationship is established between two domains, identified here as domain A and domain B, where domain B extends its trust to domain A. In this setup, a special account is created in domain A for domain B, which plays a crucial role in the authentication process between the two domains. This account, associated with domain B, is utilized for encrypting tickets for accessing services across the domains. The critical aspect to understand here is that t

```bash
lsadump::trust /patch
```

**Expected:** revealing the credentials of EXT$ in root.

### 3. Trust Account Attack (command 3)

A security vulnerability exists when a trust relationship is established between two domains, identified here as domain A and domain B, where domain B extends its trust to domain A. In this setup, a special account is created in domain A for domain B, which plays a crucial role in the authentication process between the two domains. This account, associated with domain B, is utilized for encrypting tickets for accessing services across the domains. The critical aspect to understand here is that t

```bash
.\Rubeus.exe asktgt /user:EXT$ /domain:root.local /rc4: /dc:dc.root.local /ptt
```

**Expected:** revealing the credentials of EXT$ in root.

## Placeholders to review

`EXT`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
