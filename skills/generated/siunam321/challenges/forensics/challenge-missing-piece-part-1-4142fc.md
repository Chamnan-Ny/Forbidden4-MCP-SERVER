---
id: challenge-missing-piece-part-1-4142fc
name: Missing Piece Part 1
description: I got sent this memory dump, but I can't figure out how to read it. I wonder what they were doing? Download here: https://drive.google.com/file/d/1vX1M8zlNtC8L2FTSwnaJmLW-36wTACeS/view?usp=sharing (This is a large file btw)
category: forensics
triggers: [missing piece part 1, memory_forensics, ritsec ctf 2023, missing, piece, part]
tools: [file, volatility, git]
artifacts: [.zip]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: siunam321-ctf-writeups-3c83041d9c3f
source_type: challenge
version: 1.0.0
level: technique
depends_on: [forensics-category-overview]
references: [skill:forensics-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Missing Piece Part 1

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-3c83041d9c3f.json` (`TECH-6C1BE72DBCD0F0BB`)
**Source validation:** `imported`

## When to use

- Missing Piece Part 1
- memory_forensics
- RITSEC CTF 2023

## Steps

### 1. Find the flag

In this challenge, we can download a file: As you can see, it's extension is .mem, which means this is a memory dump file, and it's size is 4.0 GB. To read a memory dump file, we can use a tool called "Volatility", which is a tool that do memory forensics, and I'll be using volatility2 and volatility3. Volatility HackTricks cheat sheet First, we need to find the OS, like the machine is Windows or Linux or MacOS: OS information: Linux version 5.4.0-84-generic (Ubuntu 18.04.1) Then, download the p

```bash
┌[siunam♥earth]-(~/ctf/RITSEC-CTF-2023/Forensics/Missing-Piece-Part-1)-[2023.04.02|16:36:42(HKT)]
└> file dump.zip
dump.zip: Zip archive data, at least v4.5 to extract, compression method=deflate
┌[siunam♥earth]-(~/ctf/RITSEC-CTF-2023/Forensics/Missing-Piece-Part-1)-[2023.04.02|16:36:43(HKT)]
└> unzip dump.zip
Archive:  dump.zip
  inflating: dump.mem
┌[siunam♥earth]-(~/ctf/RITSEC-CTF-2023/Forensics/Missing-Piece-Part-1)-[2023.04.02|16:38:06(HKT)]
└> file dump.mem
dump.mem: data
┌[siunam♥earth]-(~/ctf/RITSEC-CTF-2023/Forensics/Missing-Piece-Part-1)-[2023.04.02|16:38:13(HKT)]
└> ls -lah dump.mem
-rw-r--r-- 1 siunam nam 4.0G Mar 31 14:02 dump.mem
```

**Expected:** ┌[siunam♥earth]-(~/ctf/RITSEC-CTF-2023/Forensics/Missing-Piece-Part-1)-[2023.04.02|19:56:17(HKT)] └> python2 /opt/volatility/vol.py --profile=LinuxUbuntu18_04_1-4_18_0-25x64 -f dump.mem linux_netscan Volatility Foundation Volatility Framework 2.6.1 No suitable address space mapping found Tried to open image as: [...] MachOAddressSpace: MachO Header signature invalid MachOAddressSpace: MachO Header signature invalid [...]

### 2. Find the flag (command 2)

In this challenge, we can download a file: As you can see, it's extension is .mem, which means this is a memory dump file, and it's size is 4.0 GB. To read a memory dump file, we can use a tool called "Volatility", which is a tool that do memory forensics, and I'll be using volatility2 and volatility3. Volatility HackTricks cheat sheet First, we need to find the OS, like the machine is Windows or Linux or MacOS: OS information: Linux version 5.4.0-84-generic (Ubuntu 18.04.1) Then, download the p

```bash
┌[siunam♥earth]-(~/ctf/RITSEC-CTF-2023/Forensics/Missing-Piece-Part-1)-[2023.04.02|16:53:23(HKT)]
└> /opt/volatility3/vol.py -f dump.mem banners.Banners
Volatility 3 Framework 2.3.0
Progress:  100.00		PDB scanning finished
Offset	Banner

0x752001a0	Linux version 5.4.0-84-generic (buildd@lcy01-amd64-007) (gcc version 7.5.0 (Ubuntu 7.5.0-3ubuntu1~18.04)) #94~18.04.1-Ubuntu SMP Thu Aug 26 23:17:46 UTC 2021 (Ubuntu 5.4.0-84.94~18.04.1-generic 5.4.133)
0x75d91d94	Linux version 5.4.0-84-generic (buildd@lcy01-amd64-007) (gcc version 7.5.0 (Ubuntu 7.5.0-3ubuntu1~18.04)) #94~18.04.1-Ubuntu SMP Thu Aug 26 23:17:46 UTC 2021 (Ubuntu 5.4.0-84.94~18.04.1-generic 5.4.133)
0x12ae51948	Linux version 5.4.0-144-generic (buildd@lcy02-amd64-069) (gcc version 7.5.0 (Ubuntu 7.5.0-3ubuntu1~18.04)) #161~18.04.1-Ubuntu SMP Fri Feb 10 15:55:22 UTC 2023 (Ubuntu 5.4.0-144.161~18.04.1-generic 5.4.229)
0x12af26c90	Linux version 5.4.0-84-generic (buildd@lcy01-amd64-007) (gcc version 7.5.0 (Ubuntu 7.5.0-3ubuntu1~18.04)) #94~18.04.1-Ubuntu SMP Thu Aug 26 23:17:46 UTC 2021 (Ubuntu 5.4.0-84.94~18.04.1-generic 5.4.133)
0x13fec78d0	Linux version 5.4.0-84-generic (buildd@lcy01-amd64-007) (gcc version 7.5.0 (Ubuntu 7.5.0-3ubuntu1~18.04)) #94~18.04.1-Ubuntu SMP Thu Aug 26 23:17:46 UTC 2021 (Ubuntu 5.4.0-84.94~18.04.1-generic 5.4.133)
```

**Expected:** ┌[siunam♥earth]-(~/ctf/RITSEC-CTF-2023/Forensics/Missing-Piece-Part-1)-[2023.04.02|19:56:17(HKT)] └> python2 /opt/volatility/vol.py --profile=LinuxUbuntu18_04_1-4_18_0-25x64 -f dump.mem linux_netscan Volatility Foundation Volatility Framework 2.6.1 No suitable address space mapping found Tried to open image as: [...] MachOAddressSpace: MachO Header signature invalid MachOAddressSpace: MachO Header signature invalid [...]

### 3. Find the flag (command 3)

In this challenge, we can download a file: As you can see, it's extension is .mem, which means this is a memory dump file, and it's size is 4.0 GB. To read a memory dump file, we can use a tool called "Volatility", which is a tool that do memory forensics, and I'll be using volatility2 and volatility3. Volatility HackTricks cheat sheet First, we need to find the OS, like the machine is Windows or Linux or MacOS: OS information: Linux version 5.4.0-84-generic (Ubuntu 18.04.1) Then, download the p

```bash
┌[siunam♥earth]-(/opt/volatility/volatility/plugins/overlays/linux)-[2023.04.02|19:55:11(HKT)]-[git://master ✔]
└> mv /home/siunam/Downloads/Ubuntu18.04.1-4.18.0-25.zip .
```

**Expected:** ┌[siunam♥earth]-(~/ctf/RITSEC-CTF-2023/Forensics/Missing-Piece-Part-1)-[2023.04.02|19:56:17(HKT)] └> python2 /opt/volatility/vol.py --profile=LinuxUbuntu18_04_1-4_18_0-25x64 -f dump.mem linux_netscan Volatility Foundation Volatility Framework 2.6.1 No suitable address space mapping found Tried to open image as: [...] MachOAddressSpace: MachO Header signature invalid MachOAddressSpace: MachO Header signature invalid [...]

## Placeholders to review

`RITSEC`, `HKT`, `PDB`, `SMP`, `UTC`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
