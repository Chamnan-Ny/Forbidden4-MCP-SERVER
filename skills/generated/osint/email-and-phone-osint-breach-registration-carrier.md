---
id: email-and-phone-osint-breach-registration-carrier
name: Email and phone OSINT — breach, registration, carrier
description: Breach exposure, account registration enumeration, phone carrier/region, and identity pivots.
category: osint
triggers: [email osint, phone osint, hibp, holehe, email, phone, osint, breach, registration, carrier]
tools: [holehe]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 50
network: false
validation: imported
source_playbook: gap-email-and-phone-osint-breach-registration-carrier
source_type: technique
version: 1.0.0
level: technique
depends_on: [osint-category-overview]
references: [skill:osint-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
optional_tools: [HIBP, PhoneInfoga]
---
# Email and phone OSINT — breach, registration, carrier

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `gap-email-and-phone-osint-breach-registration-carrier.json` (`TECH-DD4625A5175E1534`)
**Source validation:** `imported`

## When to use

- email OSINT
- phone OSINT
- HIBP
- holehe

## Steps

### 1. Check breach exposure

Query HIBP for breaches and password exposure.

**Expected:** Breach list.

### 2. Enumerate accounts

Use holehe/account-check tools for email registrations.

```bash
holehe target@example.com
```

**Expected:** Service footprint.

### 3. Phone metadata

Normalize to E.164 and run PhoneInfoga/carrier lookup.

```bash
phoneinfoga scan -n +15551234567
```

**Expected:** Carrier/region and public references.

### 4. Validate

Confirm identity with a second source; avoid common-local-part false positives.

**Expected:** Verified account map.

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
