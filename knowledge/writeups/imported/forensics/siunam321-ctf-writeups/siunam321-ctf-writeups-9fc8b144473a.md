# Red Team Activity

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0FC54420739321F4`
> Repository: siunam321/CTF-Writeups
> Original path: RITSEC-CTF-2023/Forensics/Red-Team-Activity-1-4/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/RITSEC-CTF-2023/Forensics/Red-Team-Activity-1-4/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `log_analysis`
**Platform:** RITSEC CTF 2023
**Difficulty:** 

## Description

1. Red Team Activity 1 2. Red Team Activity 2 3. Red Team Activity 3 4. Red Team Activity 4

## Concept

1. Red Team Activity 1 2. Red Team Activity 2 3. Red Team Activity 3 4. Red Team Activity 4

## Objective

Reproduce the documented solution for Red Team Activity and recover the flag.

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

In this challenge, we can download a file: As you can see, it's the auth.log, which is a Linux log file that stores system authorization information, including user logins and authentication machinsm that were used. In Red Team Activity 1, we found the malicious script is _script2980.sh in /dev/shm/. Now, the challenge's question is asking "repeatedly". Which technique in red teaming is to repeatedly executing something? You guessed! "*Persistence*"! How to implement persistence in Linux? *Cronj

```bash
┌[siunam♥earth]-(~/ctf/RITSEC-CTF-2023/Forensics/Red-Team-Activity-3)-[2023.04.01|18:09:30(HKT)]
└> file auth.log
auth.log: ASCII text, with very long lines (1096)
```

### flag_recovery: Find the flag (command 2)

In this challenge, we can download a file: As you can see, it's the auth.log, which is a Linux log file that stores system authorization information, including user logins and authentication machinsm that were used. In Red Team Activity 1, we found the malicious script is _script2980.sh in /dev/shm/. Now, the challenge's question is asking "repeatedly". Which technique in red teaming is to repeatedly executing something? You guessed! "*Persistence*"! How to implement persistence in Linux? *Cronj

```bash
┌[siunam♥earth]-(~/ctf/RITSEC-CTF-2023/Forensics/Red-Team-Activity-3)-[2023.04.01|18:15:10(HKT)]
└> grep 'crontabs' auth.log
Mar 25 20:56:56 ctf-1 snoopy[14959]: [login:ubuntu ssh:((undefined)) sid:14897 tty:/dev/pts/3 (0/root) uid:root(0)/root(0) cwd:/root]: vim /var/spool/cron/crontabs/root
```

### flag_recovery: Find the flag (command 3)

In this challenge, we can download a file: As you can see, it's the auth.log, which is a Linux log file that stores system authorization information, including user logins and authentication machinsm that were used. In Red Team Activity 1, we found the malicious script is _script2980.sh in /dev/shm/. Now, the challenge's question is asking "repeatedly". Which technique in red teaming is to repeatedly executing something? You guessed! "*Persistence*"! How to implement persistence in Linux? *Cronj

```bash
┌[siunam♥earth]-(~/ctf/RITSEC-CTF-2023/Forensics/Red-Team-Activity-3)-[2023.04.01|18:10:48(HKT)]
└> echo -n '/var/spool/cron/crontabs/root' | md5sum
c1da8fd57f17c95c731c38ee630f6aea  -
```

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `RITSEC-CTF-2023/Forensics/Red-Team-Activity-1-4/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/RITSEC-CTF-2023/Forensics/Red-Team-Activity-1-4/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
