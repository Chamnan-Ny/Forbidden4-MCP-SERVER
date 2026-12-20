---
id: tryhackme-the-greenholt-phish
name: TryHackMe — The Greenholt Phish
description: # The Greenholt Phish - TryHackMe writeup Use the knowledge attained to analyze a malicious email. ## Task 1. Just another day as a SOC Analyst ### What is the Transfer Reference Number listed in the email's Subject? ### Who is the email from? ### What is his email address? ### What email address will receive a reply to this email? ### What is the Originating IP? ### Who is the owner of the Originating IP? (Do not include the "." in your answer.) ### What is the SPF record for the Return-Path domain? ### What is the DMARC record for the Return-Path domain? ### What is the name of the attachmen
category: forensics
triggers: [tryhackme the greenholt phish, task 1. just another day as a soc analyst, what is the transfer reference number listed in the email s , who is the email from, what is his email address, what email address will receive a reply to this email, what is the originating ip, who is the owner of the originating ip do not include the . , what is the spf record for the return-path domain, tryhackme]
tools: [Python]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 50
network: false
validation: imported
source_playbook: forensics-tech-div-align-center-the-greenholt-phish-tryhackme-writeup-https-tryh
source_type: technique
version: 1.0.0
level: technique
depends_on: [forensics-category-overview]
references: [skill:forensics-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# TryHackMe — The Greenholt Phish

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `forensics-tech-div-align-center-the-greenholt-phish-tryhackme-writeup-https-tryh.json` (`TECH-EFF43F4BE92AA70B`)
**Source validation:** `imported`

## When to use

- TryHackMe — The Greenholt Phish
- Task 1. Just another day as a SOC Analyst
- What is the Transfer Reference Number listed in the email's Subject?
- Who is the email from?
- What is his email address?
- What email address will receive a reply to this email?
- What is the Originating IP?
- Who is the owner of the Originating IP? (Do not include the "." in your answer.)
- What is the SPF record for the Return-Path domain?

## Steps

### 1. What is the Transfer Reference Number listed in the email's Subject?

Use the supplied code to perform the What is the Transfer Reference Number listed in the email's Subject? step.

```python
09674321
```

**Expected:** Produce the intermediate result or answer described here.

### 2. Who is the email from?

Use the supplied code to perform the Who is the email from? step.

```python
Mr. James Jackson
```

**Expected:** Produce the intermediate result or answer described here.

### 3. What is his email address?

Use the supplied code to perform the What is his email address? step.

```python
info@mutawamarine.com
```

**Expected:** Produce the intermediate result or answer described here.

### 4. What email address will receive a reply to this email?

Use the supplied code to perform the What email address will receive a reply to this email? step.

```python
info.mutawamarine@mail.com
```

**Expected:** Produce the intermediate result or answer described here.

### 5. What is the Originating IP?

Use the supplied code to perform the What is the Originating IP? step.

```python
192.119.71.157
```

**Expected:** Produce the intermediate result or answer described here.

### 6. Who is the owner of the Originating IP? (Do not include the "." in your answer.)

Use the supplied code to perform the Who is the owner of the Originating IP? (Do not include the "." in your answer.) step.

```python
Hostwinds LLC
```

**Expected:** Produce the intermediate result or answer described here.

### 7. What is the SPF record for the Return-Path domain?

Use the supplied code to perform the What is the SPF record for the Return-Path domain? step.

```python
v=spf1 include:spf.protection.outlook.com -all
```

**Expected:** Produce the intermediate result or answer described here.

### 8. What is the DMARC record for the Return-Path domain?

Use the supplied code to perform the What is the DMARC record for the Return-Path domain? step.

```python
v=DMARC1; p=quarantine; fo=1
```

**Expected:** Produce the intermediate result or answer described here.

### 9. What is the name of the attachment?

Use the supplied code to perform the What is the name of the attachment? step.

```python
SWT_#09674321____PDF__.CAB
```

**Expected:** Produce the intermediate result or answer described here.

### 10. What is the SHA256 hash of the file attachment?

Use the supplied code to perform the What is the SHA256 hash of the file attachment? step.

```python
2e91c533615a9bb8929ac4bb76707b2444597ce063d84a4b33525e25074fff3f
```

**Expected:** Produce the intermediate result or answer described here.

## Placeholders to review

`LLC`, `DMARC1`, `SWT_`, `CAB`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
