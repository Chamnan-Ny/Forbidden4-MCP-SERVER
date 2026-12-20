---
id: challenge-phishing-emails-5-938c54
name: Phishing Emails 5
description: A Sales Executive at Greenholt PLC received an email that he didn't expect to receive from a customer. He claims that the customer never uses generic greetings such as "Good day" and didn't expect any amount of money to be transferred to his account. The email also contains an attachment that he never requested. He forwarded the email to the SOC (Security Operations Center) department for further investigation. Investigate the email sample to determine if it is legitimate. Tip: Open the EML file with Thunderbird. Deploy the machine attached to this task; it will be visible in the split-screen 
category: web
triggers: [phishing emails 5, general, unknown, phishing, emails]
tools: [file, whois]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: jesusgavancho-tryhackme-and-hackthebox-54b027ae29b2
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Phishing Emails 5

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-tryhackme-and-hackthebox-54b027ae29b2.json` (`TECH-7353F5FE53060CA8`)
**Source validation:** `imported`

## When to use

- Phishing Emails 5
- general
- Unknown

## Steps

### 1. Just another day as a SOC Analyst..

A Sales Executive at Greenholt PLC received an email that he didn't expect to receive from a customer. He claims that the customer never uses generic greetings such as "Good day" and didn't expect any amount of money to be transferred to his account. The email also contains an attachment that he never requested. He forwarded the email to the SOC (Security Operations Center) department for further investigation. Investigate the email sample to determine if it is legitimate. Tip: Open the EML file Documented artifact: with thunderbird more view source X-Originating-IP: [x.x.x.x] Received: from {target_ip} (EHLO sub.redacted.com) (x.x.x.x) by mta4212.mail.bf1.yahoo.com with SMTP; Wed, 10 Jun 2020 05:58:54 +0000 Received: from hwsrv-737338.hostwindsdns.com ([{target_ip}]:51810 helo=mutawamarine.com) by sub.redacted.com with esmtp (Exim 4.80) (envelope-from )

**Expected:** go to show split view / open challenge.eml with Thunderbird email

### 2. Just another day as a SOC Analyst.. (command 2)

A Sales Executive at Greenholt PLC received an email that he didn't expect to receive from a customer. He claims that the customer never uses generic greetings such as "Good day" and didn't expect any amount of money to be transferred to his account. The email also contains an attachment that he never requested. He forwarded the email to the SOC (Security Operations Center) department for further investigation. Investigate the email sample to determine if it is legitimate. Tip: Open the EML file Documented artifact: use https://db-ip.com/ and search {target_ip} Address type IPv4 Hostname client-192-119-71-157.hostwindsdns.com ASN 54290 - HOSTWINDS ISP Hostwinds LLC. Connection Hosting

**Expected:** go to show split view / open challenge.eml with Thunderbird email

### 3. Just another day as a SOC Analyst.. (command 3)

A Sales Executive at Greenholt PLC received an email that he didn't expect to receive from a customer. He claims that the customer never uses generic greetings such as "Good day" and didn't expect any amount of money to be transferred to his account. The email also contains an attachment that he never requested. He forwarded the email to the SOC (Security Operations Center) department for further investigation. Investigate the email sample to determine if it is legitimate. Tip: Open the EML file Documented artifact: with https://dmarcian.com/spf-survey/ enter domain mutawamarine.com survey domain

**Expected:** go to show split view / open challenge.eml with Thunderbird email

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
