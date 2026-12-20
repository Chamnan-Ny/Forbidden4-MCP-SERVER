---
id: challenge-email-injections-115eb5
name: Email Injections
description: The message will be sent to the recipient and recipient1 accounts.
category: web
triggers: [email injections, xss, unknown, email, injections]
tools: [file, john]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: shishirsub10-hacktricks-6e33496fffd5
source_type: challenge
version: 1.0.0
level: advanced
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Email Injections

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-6e33496fffd5.json` (`TECH-71824B4D2AFD3155`)
**Source validation:** `imported`

## When to use

- Email Injections
- xss
- Unknown

## Steps

### 1. Inject Cc and Bcc after sender argument

The message will be sent to the recipient and recipient1 accounts.

**Expected:** From:sender@domain.com%0ACc:recipient@domain.co,%0ABcc:recipient1@domain.com

### 2. Inject argument

The message will be sent to the original recipient and the attacker account.

**Expected:** From:sender@domain.com%0ATo:attacker@domain.com

### 3. Inject Subject argument

The fake subject will be added to the original subject and in some cases will replace it. It depends on the mail service behavior.

**Expected:** From:sender@domain.com%0ASubject:This is%20Fake%20Subject

### 4. Change the body of the message

Inject a two-line feed, then write your message to change the body of the message.

**Expected:** From:sender@domain.com%0A%0AMy%20New%20%0Fake%20Message.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
