# Moodle

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5F3C7C4AA8AE73EE`
> Repository: shishirsub10/hacktricks
> Original path: network-services-pentesting/pentesting-web/moodle.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/pentesting-web/moodle.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

I found that the automatic tools are pretty useless finding vulnerabilities affecting the moodle version. You can check for them in https://snyk.io/vuln/composer:moodle%2Fmoodle

## Concept

I found that the automatic tools are pretty useless finding vulnerabilities affecting the moodle version. You can check for them in https://snyk.io/vuln/composer:moodle%2Fmoodle

## Objective

Reproduce the documented solution for Moodle and recover the flag.

## Prerequisites

- Install: pip3 install droopescan; pip3 install git+https://github.com/dionach/CMSmap.git

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- RCE
- Dump Credentials from database

## Tools

python, file, git

## Phases

### exploitation: **RCE**

You need to have manager role and you can install plugins inside the "Site administration" tab\*\*:\*\* If you are manager you may still need to activate this option. You can see how ins the moodle privilege escalation PoC: https://github.com/HoangKien1020/CVE-2020-14321. Then, you can install the following plugin that contains the classic pentest-monkey php rev shell (_before uploading it you need to decompress it, change the IP and port of the revshell and crompress it again_) {% file src="../

```bash
http://domain.com//blocks/rce/lang/en/block_rce.php?cmd=id
```

### exfiltration: Dump Credentials from database

Bug bounty tip: sign up for Intigriti, a premium bug bounty platform created by hackers, for hackers! Join us at https://go.intigriti.com/hacktricks today, and start earning bounties up to $100,000! {% embed url="https://go.intigriti.com/hacktricks" %} Learn AWS hacking from zero to hero with htARTE (HackTricks AWS Red Team Expert)! Other ways to support HackTricks: If you want to see your company advertised in HackTricks or download HackTricks in PDF Check the SUBSCRIPTION PLANS! Get the offici

```bash
/usr/local/bin/mysql -u  --password= -e "use moodle; select email,username,password from mdl_user; exit"
```

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `network-services-pentesting/pentesting-web/moodle.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/pentesting-web/moodle.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
