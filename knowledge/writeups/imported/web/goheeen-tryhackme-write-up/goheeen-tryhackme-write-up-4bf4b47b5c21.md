# Hydra

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D192B644BB8A8180`
> Repository: GohEeEn/TryHackMe-Write-Up
> Original path: Hydra/README.md
> Source: https://github.com/GohEeEn/TryHackMe-Write-Up/blob/7cdb35f8e325d6bab1fec3912b81348ce6f0aebc/Hydra/README.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Username has been given on the question Take rockyou.txt as the bruteforce wordlist, which allows you to solve it faster (Something is wrong after 30+ unsuccessful cracks). For Kali Linux user, it is provided in path _/etc/share/wordlists/rockyou.txt.gz_

## Concept

Username has been given on the question Take rockyou.txt as the bruteforce wordlist, which allows you to solve it faster (Something is wrong after 30+ unsuccessful cracks). For Kali Linux user, it is provided in path _/etc/share/wordlists/rockyou.txt.gz_

## Objective

Reproduce the documented solution for Hydra and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Hydra Commands
- SSH
- POST WEB FORM
- POST WEB FORM (command 2)

## Tools

hashcat, hydra

## Phases

### analysis: Hydra Commands

Perform the documented Hydra Commands step.

```bash
hydra [FLAG] server service [OPTIONS]
    man hydra
```

### analysis: SSH

Perform the documented SSH step.

```bash
hydra -l  -P   -t  ssh
```

### analysis: POST WEB FORM

Hydra can be used to bruteforce web forms too, just make sure what type of requests it is making (ie. GET or POST methods) For example, HTTP-POST-FORM : Static username with wordlists for password Static password with wordlists for username L | indicates use the following username list p | Single password

```bash
hydra -l  -P  http-post-form "/:username=^USER^&password=<REDACTED_SECRET>" -V
```

### analysis: POST WEB FORM (command 2)

Hydra can be used to bruteforce web forms too, just make sure what type of requests it is making (ie. GET or POST methods) For example, HTTP-POST-FORM : Static username with wordlists for password Static password with wordlists for username L | indicates use the following username list p | Single password

```bash
hydra -L  -p  http-post-form "/:username=^USER^&password=<REDACTED_SECRET>"
```

## Source

- Repository: `GohEeEn/TryHackMe-Write-Up`
- Path: `Hydra/README.md`
- Commit: `7cdb35f8e325d6bab1fec3912b81348ce6f0aebc`
- URL: https://github.com/GohEeEn/TryHackMe-Write-Up/blob/7cdb35f8e325d6bab1fec3912b81348ce6f0aebc/Hydra/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
