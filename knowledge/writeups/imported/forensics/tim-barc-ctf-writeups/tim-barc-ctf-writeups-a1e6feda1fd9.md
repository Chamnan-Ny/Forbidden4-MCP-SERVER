# ironshade

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BA217DBC93EB8085`
> Repository: tim-barc/ctf_writeups
> Original path: writeups/ironshade.pdf
> Source: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/ironshade.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

IronShade Platform: TryHackMe Category: Endpoint Forensics Difficulty: Medium Tools Used: bash Summary: This challenge involved investigating a compromised Linux host, requiring you to identify malicious users, cronjobs, processes, services, and packages. I am very new to Linux forensics; therefore, this challenge was relatively difficult, however, with enough patience, you can easily complete this challenge. Scenario: Based on the threat intel report received, an infamous hacking group, IronShade, has been observed targeting Linux servers across the region. Our team had set up a honeypot and exposed weak SSH and ports to get attacked by the APT group and understand their attack patterns. You are provided with one of the compromised Linux servers. Your task as a Security Analyst is to perform a thorough compromise assessment on the Linux server and identify the attack footprints. Some th

## Concept

IronShade Platform: TryHackMe Category: Endpoint Forensics Difficulty: Medium Tools Used: bash Summary: This challenge involved investigating a compromised Linux host, requiring you to identify malicious users, cronjobs, processes, services, and packages. I am very new to Linux forensics; therefore, this challenge was relatively difficult, however, with enough patience, you can easily complete this challenge. Scenario: Based on the threat intel report received, an infamous hacking group, IronShade, has been observed targeting Linux servers across the region. Our team had set up a honeypot and exposed weak SSH and ports to get attacked by the APT group and understand their attack patterns. You are provided with one of the compromised Linux servers. Your task as a Security Analyst is to perform a thorough compromise assessment on the Linux server and identify the attack footprints. Some th

## Objective

Reproduce the documented solution for ironshade and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** /etc/machine-id

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
cat /etc/machine-id
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```bash
sudo ls -al /var/spool/cron/crontabs/
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```bash
sudo crontab -l -u root
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```bash
sudo ps auxf | grep "home"
```

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

```bash
ps aux -u microservice
```

## Source

- Repository: `tim-barc/ctf_writeups`
- Path: `writeups/ironshade.pdf`
- Commit: `0dde10d9fa516621040828b60a2a91584ba07515`
- URL: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/ironshade.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
