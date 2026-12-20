# Phishing Emails 5

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7353F5FE53060CA8`
> Repository: jesusgavancho/TryHackMe_and_HackTheBox
> Original path: Phishing Emails 5.md
> Source: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Phishing%20Emails%205.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

A Sales Executive at Greenholt PLC received an email that he didn't expect to receive from a customer. He claims that the customer never uses generic greetings such as "Good day" and didn't expect any amount of money to be transferred to his account. The email also contains an attachment that he never requested. He forwarded the email to the SOC (Security Operations Center) department for further investigation. Investigate the email sample to determine if it is legitimate. Tip: Open the EML file with Thunderbird. Deploy the machine attached to this task; it will be visible in the split-screen view once it is ready. If you don't see a virtual machine load then click the Show Split View button

## Concept

A Sales Executive at Greenholt PLC received an email that he didn't expect to receive from a customer. He claims that the customer never uses generic greetings such as "Good day" and didn't expect any amount of money to be transferred to his account. The email also contains an attachment that he never requested. He forwarded the email to the SOC (Security Operations Center) department for further investigation. Investigate the email sample to determine if it is legitimate. Tip: Open the EML file with Thunderbird. Deploy the machine attached to this task; it will be visible in the split-screen view once it is ready. If you don't see a virtual machine load then click the Show Split View button

## Objective

Reproduce the documented solution for Phishing Emails 5 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Just another day as a SOC Analyst..
- Just another day as a SOC Analyst.. (command 2)
- Just another day as a SOC Analyst.. (command 3)

## Tools

file, whois

## Phases

### analysis: Just another day as a SOC Analyst..

A Sales Executive at Greenholt PLC received an email that he didn't expect to receive from a customer. He claims that the customer never uses generic greetings such as "Good day" and didn't expect any amount of money to be transferred to his account. The email also contains an attachment that he never requested. He forwarded the email to the SOC (Security Operations Center) department for further investigation. Investigate the email sample to determine if it is legitimate. Tip: Open the EML file

Documented artifact:
with thunderbird more view source

X-Originating-IP: [x.x.x.x]
Received: from {target_ip}  (EHLO sub.redacted.com) (x.x.x.x)
  by mta4212.mail.bf1.yahoo.com with SMTP; Wed, 10 Jun 2020 05:58:54 +0000
Received: from hwsrv-737338.hostwindsdns.com ([{target_ip}]:51810 helo=mutawamarine.com)
	by sub.redacted.com with esmtp (Exim 4.80)
	(envelope-from )

**Expected:** go to show split view / open challenge.eml with Thunderbird email

### analysis: Just another day as a SOC Analyst.. (command 2)

A Sales Executive at Greenholt PLC received an email that he didn't expect to receive from a customer. He claims that the customer never uses generic greetings such as "Good day" and didn't expect any amount of money to be transferred to his account. The email also contains an attachment that he never requested. He forwarded the email to the SOC (Security Operations Center) department for further investigation. Investigate the email sample to determine if it is legitimate. Tip: Open the EML file

Documented artifact:
use https://db-ip.com/
and search {target_ip}

Address type	IPv4  
Hostname	client-192-119-71-157.hostwindsdns.com
ASN	54290 - HOSTWINDS
ISP	Hostwinds LLC.
Connection	Hosting

**Expected:** go to show split view / open challenge.eml with Thunderbird email

### analysis: Just another day as a SOC Analyst.. (command 3)

A Sales Executive at Greenholt PLC received an email that he didn't expect to receive from a customer. He claims that the customer never uses generic greetings such as "Good day" and didn't expect any amount of money to be transferred to his account. The email also contains an attachment that he never requested. He forwarded the email to the SOC (Security Operations Center) department for further investigation. Investigate the email sample to determine if it is legitimate. Tip: Open the EML file

Documented artifact:
with https://dmarcian.com/spf-survey/

enter domain
mutawamarine.com
survey domain

**Expected:** go to show split view / open challenge.eml with Thunderbird email

## Source

- Repository: `jesusgavancho/TryHackMe_and_HackTheBox`
- Path: `Phishing Emails 5.md`
- Commit: `79a1966038832fba66dd39cfa0d8a08622530192`
- URL: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Phishing%20Emails%205.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
