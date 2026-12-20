---
id: challenge-email-analysis-22dcb9
name: email analysis
description: InQuest Labs Message Header Analyzer Analyses message header of email. It helps to check the phishing emails. PhishTool Combines threat intelligence, OSINT, email metadata and battle tested auto-analysis pathways into one powerful phishing response platform. Simple Email Reputation Paste the sender’s email address to check if the address is suspicious. VirusTotal
category: pwn
triggers: [email analysis, general, unknown, email, analysis]
tools: [strings, file, cyberchef, dig]
artifacts: [.xml]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-32fc4841c053
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# email analysis

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-32fc4841c053.json` (`TECH-FB2D82711E21A397`)
**Source validation:** `imported`

## When to use

- email analysis
- general
- Unknown

## Steps

### 1. Mosint

Mosint is an automated e-mail OSINT tool.

```bash
mosint example@example.com
```

### 2. Email Source Analysis

We can see the email source in each provider or execute the following commands. Check the following headers to distinguish whether it is spoofed.

```bash
open example.xml
strings example.eml
```

### 3. Check SPF, DKIM, DMARC Records of Domain

To confirm if these records exist in a domain, use dig command. If not exist, the domain may be spoofed, or may be categorized spam by some email providers. Also we can check that using online tools such as MxToolbox.

```bash
dig example.com txt
```

### 4. Check DKIM Record

To check DKIM record, we need to specify the DKIM selector. It can be found in s= header value of dkim section in email header such as Authentication-Results. For example, In this case, we execute dig s1234.example.com txt .

```bash
dig selector._domainkey.example.com txt

# output examples:
selector._domainkey.example.com  IN  TXT  k=rsa;p=J8eTBu224i086iK
selector._domainkey.example.com  IN  TXT  "selector._domainkey.example.com. 0  IN  TXT  "v=DKIM1; p=ABC...123;""
```

### 5. Check DKIM Record (command 2)

To check DKIM record, we need to specify the DKIM selector. It can be found in s= header value of dkim section in email header such as Authentication-Results. For example, In this case, we execute dig s1234.example.com txt .

```bash
Authentication-Results: mx.google.com;
  dkim=pass header.i=@example.com header.s=s1234 header.b=ABCDEF123
```

## Placeholders to review

`TXT`, `DKIM1`, `ABC`, `ABCDEF123`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
