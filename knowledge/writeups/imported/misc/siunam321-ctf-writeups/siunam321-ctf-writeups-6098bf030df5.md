# Specialer

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DCFF09E05EE51DBA`
> Repository: siunam321/CTF-Writeups
> Original path: picoCTF-2023/General-Skills/Specialer/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/picoCTF-2023/General-Skills/Specialer/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** 

## Description

Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Specialer and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Find the flag
- Find the flag (command 2)
- Find the flag (command 3)

## Tools

file

## Phases

### flag_recovery: Find the flag

In this challenge, we can SSH into the instance machine: As you can see, looks like we're inside a restricted Bash shell, and we can only run some commands. According to HackTricks, we can use echo to list directories: Let's do that! Oh! We found 3 directories: abra, ala, sim. abra/: ala/: sim/: But how do we *read* those files?? After fumbling around, I found that we can press the Tab key to list out all commands: Hmm... The bash command looks sussy. Then, according to GTFOBins, we can use bash

```bash
┌[siunam♥earth]-(~/ctf/picoCTF-2023)-[2023.03.17|16:59:59(HKT)]
└> ssh -p 63130 ctf-player@saturn.picoctf.net
The authenticity of host '[saturn.picoctf.net]:63130 ([{target_ip}]:63130)' can't be established.
ED25519 key fingerprint is SHA256:lMXKIC17ONzyUJx7ZYBY5VSwoxCz20uq5/Nm+IhXKew.
This key is not known by any other names.
Are you sure you want to continue connecting (yes/no/[fingerprint])? yes
Warning: Permanently added '[saturn.picoctf.net]:63130' (ED25519) to the list of known hosts.
ctf-player@saturn.picoctf.net's password:
<REDACTED_SECRET>
```

### flag_recovery: Find the flag (command 2)

In this challenge, we can SSH into the instance machine: As you can see, looks like we're inside a restricted Bash shell, and we can only run some commands. According to HackTricks, we can use echo to list directories: Let's do that! Oh! We found 3 directories: abra, ala, sim. abra/: ala/: sim/: But how do we *read* those files?? After fumbling around, I found that we can press the Tab key to list out all commands: Hmm... The bash command looks sussy. Then, according to GTFOBins, we can use bash

```bash
Specialer$ whoami
-bash: whoami: command not found
Specialer$ id
-bash: id: command not found
Specialer$ pwd
/home/ctf-player
```

### flag_recovery: Find the flag (command 3)

In this challenge, we can SSH into the instance machine: As you can see, looks like we're inside a restricted Bash shell, and we can only run some commands. According to HackTricks, we can use echo to list directories: Let's do that! Oh! We found 3 directories: abra, ala, sim. abra/: ala/: sim/: But how do we *read* those files?? After fumbling around, I found that we can press the Tab key to list out all commands: Hmm... The bash command looks sussy. Then, according to GTFOBins, we can use bash

```bash
Specialer$ echo *
abra ala sim
```

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `picoCTF-2023/General-Skills/Specialer/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/picoCTF-2023/General-Skills/Specialer/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
