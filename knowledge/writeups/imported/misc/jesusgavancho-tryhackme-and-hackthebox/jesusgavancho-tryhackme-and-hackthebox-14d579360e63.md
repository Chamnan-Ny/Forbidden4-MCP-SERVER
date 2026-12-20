# Pwnkit

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E3FB8E0AD3B1176A`
> Repository: jesusgavancho/TryHackMe_and_HackTheBox
> Original path: Pwnkit.md
> Source: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Pwnkit.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

In other words, it affects virtually every mainstream Linux system on the planet. This room will provide an overview of the vulnerability, as well as recommendations to patch affected systems. A vulnerable machine has also been attached to allow you to try the vulnerability for yourself! Without further ado, let's begin.*

## Concept

In other words, it affects virtually every mainstream Linux system on the planet. This room will provide an overview of the vulnerability, as well as recommendations to patch affected systems. A vulnerable machine has also been attached to allow you to try the vulnerability for yourself! Without further ado, let's begin.*

## Objective

Reproduce the documented solution for Pwnkit and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- What is Polkit?
- ssh
- ssh (command 2)
- ssh (command 3)

## Tools

file

## Phases

### analysis: What is Polkit?

lkit can be used to determine whether you have the requisite permissions. It is integrated with systemd and is much more configurable than the traditional sudo system. Indeed, it is sometimes referred to as the "sudo of systemd", providing a granular system with which to assign permissions to users. When interacting with polkit we can use the pkexec utility — it is this program that contains the Pwnkit vulnerability. As an example of using the utility, attempting to run the useradd command throu

**Expected:** pkexec useradd test1234

### analysis: ssh

==tryhackme:TryHackMe123!== ==<REDACTED_FLAG>==

```bash
gcc cve-2021-4034-poc.c -o exploit
```

### analysis: ssh (command 2)

==tryhackme:TryHackMe123!== ==<REDACTED_FLAG>==

```bash
./exploit
```

### analysis: ssh (command 3)

==tryhackme:TryHackMe123!== ==<REDACTED_FLAG>==

```bash
cd /root/flag.txt
```

## Source

- Repository: `jesusgavancho/TryHackMe_and_HackTheBox`
- Path: `Pwnkit.md`
- Commit: `79a1966038832fba66dd39cfa0d8a08622530192`
- URL: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Pwnkit.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
