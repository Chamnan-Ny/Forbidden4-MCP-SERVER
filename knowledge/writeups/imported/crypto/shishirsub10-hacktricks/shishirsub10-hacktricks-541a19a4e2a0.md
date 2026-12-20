# Sudo/Admin Groups

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-392D1FB1D4275379`
> Repository: shishirsub10/hacktricks
> Original path: linux-unix/privilege-escalation/interesting-groups-linux-pe.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/linux-unix/privilege-escalation/interesting-groups-linux-pe.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Learn AWS hacking from zero to hero with htARTE (HackTricks AWS Red Team Expert)! Other ways to support HackTricks: If you want to see your company advertised in HackTricks or download HackTricks in PDF Check the SUBSCRIPTION PLANS! Get the official PEASS & HackTricks swag Discover The PEASS Family, our collection of exclusive NFTs Join the 💬 Discord group or the telegram group or follow us on Twitter 🐦 @carlospolopm. Share your hacking tricks by submitting PRs to the HackTricks and HackTricks Cloud github repos.

## Concept

Learn AWS hacking from zero to hero with htARTE (HackTricks AWS Red Team Expert)! Other ways to support HackTricks: If you want to see your company advertised in HackTricks or download HackTricks in PDF Check the SUBSCRIPTION PLANS! Get the official PEASS & HackTricks swag Discover The PEASS Family, our collection of exclusive NFTs Join the 💬 Discord group or the telegram group or follow us on Twitter 🐦 @carlospolopm. Share your hacking tricks by submitting PRs to the HackTricks and HackTricks Cloud github repos.

## Objective

Reproduce the documented solution for Sudo/Admin Groups and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- PE - Method 1
- PE - Method 2
- PE - Method 2 (command 2)
- PE - Method 2 (command 3)

## Tools

file, docker

## Phases

### analysis: **PE - Method 1**

Sometimes, by default \(or because some software needs it\) inside the /etc/sudoers file you can find some of these lines: This means that any user that belongs to the group sudo or admin can execute anything as sudo. If this is the case, to become root you can just execute:

```bash
# Allow members of group sudo to execute any command
%sudo	ALL=(ALL:ALL) ALL

# Allow members of group admin to execute any command
%admin 	ALL=(ALL:ALL) ALL
```

**Expected:** sudo su

### analysis: PE - Method 2

Find all suid binaries and check if there is the binary Pkexec: If you find that the binary pkexec is a SUID binary and you belong to sudo or admin, you could probably execute binaries as sudo using pkexec. Check the contents of: There you will find which groups are allowed to execute pkexec and by default in some linux can appear some of the groups sudo or admin. To become root you can execute: If you try to execute pkexec and you get this error: It's not because you don't have permissions but

```bash
find / -perm -4000 2>/dev/null
```

### analysis: PE - Method 2 (command 2)

Find all suid binaries and check if there is the binary Pkexec: If you find that the binary pkexec is a SUID binary and you belong to sudo or admin, you could probably execute binaries as sudo using pkexec. Check the contents of: There you will find which groups are allowed to execute pkexec and by default in some linux can appear some of the groups sudo or admin. To become root you can execute: If you try to execute pkexec and you get this error: It's not because you don't have permissions but

```bash
cat /etc/polkit-1/localauthority.conf.d/*
```

### analysis: PE - Method 2 (command 3)

Find all suid binaries and check if there is the binary Pkexec: If you find that the binary pkexec is a SUID binary and you belong to sudo or admin, you could probably execute binaries as sudo using pkexec. Check the contents of: There you will find which groups are allowed to execute pkexec and by default in some linux can appear some of the groups sudo or admin. To become root you can execute: If you try to execute pkexec and you get this error: It's not because you don't have permissions but

```bash
pkexec "/bin/sh" #You will be prompted for your user password
```

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `linux-unix/privilege-escalation/interesting-groups-linux-pe.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/linux-unix/privilege-escalation/interesting-groups-linux-pe.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
