---
id: challenge-active-directory-basics-1-751c33
name: Active Directory Basics(1)
description: Microsoft's Active Directory is the backbone of the corporate world. It simplifies the management of devices and users within a corporate environment. In this room, we'll take a deep dive into the essential components of Active Directory. Room Objectives In this room, we will learn about Active Directory and will become familiar with the following topics What Active Directory is What an Active Directory Domain is What components go into an Active Directory Domain Forests and Domain Trust And much more! Room Prerequisites General familiarity with Windows. Check the Windows Fundamentals module f
category: misc
triggers: [active directory basics 1, general, unknown, active, directory, basics]
tools: [file]
artifacts: [.png]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-tryhackme-and-hackthebox-1770666e4871
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Active Directory Basics(1)

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-tryhackme-and-hackthebox-1770666e4871.json` (`TECH-BABE011CE63C7958`)
**Source validation:** `imported`

## When to use

- Active Directory Basics(1)
- general
- Unknown

## Steps

### 1. Windows Domains

Picture yourself administering a small business network with only five computers and five employees. In such a tiny network, you will probably be able to configure each computer separately without a problem. You will manually log into each computer, create users for whoever will use them, and make specific configurations for each employee's accounts. If a user's computer stops working, you will probably go to their place and fix the computer on-site. While this sounds like a very relaxed lifesty Documented artifact: ### Active Directory The core of any Windows Domain is the Active Directory Domain Service (AD DS). This service acts as a catalogue that holds the information of all of the "objects" that exist on your network. Amongst the many objects supported by AD, we have users, groups, machines, printers, shares and many others. Let's look at some of them: Users Users are one of the most common object types in Active Directory. Users are one of the objects known as security principal

**Expected:** ┌──(kali㉿kali)-[~/Downloads/learning_shell] └─$ xfreerdp /u:THM\Administrator /p:'Password321' /v:{target_ip} /size:90% ... What is the name of the network share used to distribute GPOs to domain machines? *SYSVOL* Can a GPO be used to apply settings to users and computers? (yay/nay) *yay* ### Authentication Methods When using Windows domains, all credentials are stored in the Domain Controllers. Whenever a user tries to authenticate to a service using domain credentials, the service will need t

### 2. Windows Domains (command 2)

Picture yourself administering a small business network with only five computers and five employees. In such a tiny network, you will probably be able to configure each computer separately without a problem. You will manually log into each computer, create users for whoever will use them, and make specific configurations for each employee's accounts. If a user's computer stops working, you will probably go to their place and fix the computer on-site. While this sounds like a very relaxed lifesty Documented artifact: Log into Sophie's account with your new password and retrieve a flag from Sophie's desktop. Note: When connecting via RDP, use `THM\sophie` as the username to specify you want to log in using the user sophie on the THM domain.

**Expected:** ┌──(kali㉿kali)-[~/Downloads/learning_shell] └─$ xfreerdp /u:THM\Administrator /p:'Password321' /v:{target_ip} /size:90% ... What is the name of the network share used to distribute GPOs to domain machines? *SYSVOL* Can a GPO be used to apply settings to users and computers? (yay/nay) *yay* ### Authentication Methods When using Windows domains, all credentials are stored in the Domain Controllers. Whenever a user tries to authenticate to a service using domain credentials, the service will need t

### 3. Windows Domains (command 3)

Picture yourself administering a small business network with only five computers and five employees. In such a tiny network, you will probably be able to configure each computer separately without a problem. You will manually log into each computer, create users for whoever will use them, and make specific configurations for each employee's accounts. If a user's computer stops working, you will probably go to their place and fix the computer on-site. While this sounds like a very relaxed lifesty Documented artifact: ![[Pasted image 20220825111542.png]] What was the flag found on Sophie's desktop? *<REDACTED_FLAG>* The process of granting privileges to a user over some OU or other AD Object is called... *Delegation* ### Managing Computers in AD By default, all the machines that join a domain (except for the DCs) will be put in the container called "Computers". If we check our DC, we will see that some devices are already there: We can see some servers, some laptops and some PCs correspo

**Expected:** ┌──(kali㉿kali)-[~/Downloads/learning_shell] └─$ xfreerdp /u:THM\Administrator /p:'Password321' /v:{target_ip} /size:90% ... What is the name of the network share used to distribute GPOs to domain machines? *SYSVOL* Can a GPO be used to apply settings to users and computers? (yay/nay) *yay* ### Authentication Methods When using Windows domains, all credentials are stored in the Domain Controllers. Whenever a user tries to authenticate to a service using domain credentials, the service will need t

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
