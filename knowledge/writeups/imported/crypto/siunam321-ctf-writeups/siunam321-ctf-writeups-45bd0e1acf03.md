# MalBuster

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-32566BBCC85F3190`
> Repository: siunam321/CTF-Writeups
> Original path: TryHackMe/MalBuster/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/TryHackMe/MalBuster/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** TryHackMe
**Difficulty:** 

## Description

Welcome to my another writeup! In this TryHackMe MalBuster room, you'll learn: Malware static analysis and more! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this TryHackMe MalBuster room, you'll learn: Malware static analysis and more! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for MalBuster and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Question 1 - Based on the ARCHITECTURE of the binary, is `malbuster_1` a 32-bit or a 64-bit application? (32-bit/64-bit)
- Question 2 - What is the MD5 hash of `malbuster_1`?
- Question 4 - Based on VirusTotal detection, what is the malware signature of `malbuster_2` according to Avira?
- Question 6 - Based on the `VS_VERSION_INFO` header, what is the original name of `malbuster_2`?

## Tools

strings, file

## Phases

### analysis: Question 1 - Based on the ARCHITECTURE of the binary, is `malbuster_1` a 32-bit or a 64-bit application? (32-bit/64-bit)

We can find the malware samples on /home/ubuntu/Desktop/Samples: To view the architecture of the binary, we can use Linux command file: As you can see, it's an PE32 executable, or Portable Executable 32-bit! Answer: 32-bit

```bash
ubuntu@ip-10-10-8-127:~/Desktop/Samples$ file malbuster_1
malbuster_1: PE32 executable (GUI) Intel 80386, for MS Windows
```

**Expected:** ubuntu@ip-10-10-8-127:~/Desktop/Samples$ ls -lah
total 1.8M
drwxrwxr-x 2 ubuntu ubuntu 4.0K Sep 21 12:11 .
drwxr-xr-x 3 ubuntu ubuntu 4.0K Sep 21 12:33 ..
-rw-rw-r-- 1 ubuntu ubuntu 152K Feb 20  2022 malbuster_1
-rw-rw-r-- 1 ubuntu ubuntu 835K Jul 24  2021 malbuster_2
-rw-r--r-- 1 ubuntu ubuntu 544K Sep 14 13:40 malbuster_3
-rw-r--r-- 1 ubuntu ubuntu 247K Sep 14 13:40 malbuster_4

### analysis: Question 2 - What is the MD5 hash of `malbuster_1`?

To view the MD5 hash of a file, we can use Linux command md5sum:

```bash
ubuntu@ip-10-10-8-127:~/Desktop/Samples$ md5sum malbuster_1
4348da65e4aeae6472c7f97d6dd8ad8f  malbuster_1
```

### analysis: Question 4 - Based on VirusTotal detection, what is the malware signature of `malbuster_2` according to Avira?

Again, repeat question 2 and 3, but with executable malbuster_2: However, I found that this "Avira (no cloud)" signature is incorrect. After fumbling around, I was able to find the correct signature in metadefender.opswat.com: Answer: TR/AD.AgentTesla.jplkg

```bash
ubuntu@ip-10-10-8-127:~/Desktop/Samples$ file malbuster_2
malbuster_2: PE32 executable (GUI) Intel 80386 Mono/.Net assembly, for MS Windows
ubuntu@ip-10-10-8-127:~/Desktop/Samples$ md5sum malbuster_2
1d7ebed1baece67a31ce0a17a0320cb2  malbuster_2
```

### analysis: Question 6 - Based on the `VS_VERSION_INFO` header, what is the original name of `malbuster_2`?

In this question, we can use pe-tree to dissecting PE headers: Then, you'll see the VS_VERSION_INFO header in DOS_HEADER: Answer: 7JYpE.exe

```bash
ubuntu@ip-10-10-8-127:~/Desktop/Samples$ pe-tree malbuster_2
```

### analysis: Question 7 - Using the hash of `malbuster_3`, what is its malware signature based on [abuse.ch](https://abuse.ch/)?

Find the MD5 hash of malbuster_3: In abuse.ch, we can use the "Malware Bazaar" database to search through different malware: Found it! Answer: TrickBot

```bash
ubuntu@ip-10-10-8-127:~/Desktop/Samples$ md5sum malbuster_3
47ba62ce119f28a55f90243a4dd8d324  malbuster_3
```

### analysis: Question 8 - Using the hash of `malbuster_4`, what is its malware signature based on [abuse.ch](https://abuse.ch/)?

Same as previous question: Answer: ZLoader

```bash
ubuntu@ip-10-10-8-127:~/Desktop/Samples$ md5sum malbuster_4
061057161259e3df7d12dccb363e56f9  malbuster_4
```

### analysis: Question 9 - What is the message found in the `DOS_STUB` of `malbuster_4`?

Again, same as question 6: Answer: !This Salfram cannot be run in DOS mode.

```bash
ubuntu@ip-10-10-8-127:~/Desktop/Samples$ pe-tree malbuster_4
```

### analysis: Question 11 - Using `capa`, how many anti-VM instructions were identified in `malbuster_1`?

In here, we can use capa: capa is an open-source tool to identify capabilities in executable files. Answer: 3

**Expected:** ubuntu@ip-10-10-8-127:~/Desktop/Samples$ capa malbuster_1
[...]
+------------------------+------------------------------------------------------------------------------------+
| ATT&CK Tactic          | ATT&CK Technique                                                                   |
|------------------------+------------------------------------------------------------------------------------|
| DEFENSE EVASION        | Obfuscated Files or Information T1027                                              |
|                        | Virtualization/Sandbox Evasion::System Checks T1497.001                            |
+------------------------+------------------------------------------------------------------------------------+

+-----------------------------+-------------------------------------------------------------------------------+
| MBC Objective               | MBC Behavior                                                                  |
|-----------------------------+--------

### analysis: Question 12 - Using `capa`, which binary can log keystrokes?

As you can see, malbuster_3 has a capability called log keystrokes. Answer: malbuster_3

**Expected:** ubuntu@ip-10-10-8-127:~/Desktop/Samples$ capa malbuster_3
[...]
+------------------------+------------------------------------------------------------------------------------+
| ATT&CK Tactic          | ATT&CK Technique                                                                   |
|------------------------+------------------------------------------------------------------------------------|
| COLLECTION             | Input Capture::Keylogging T1056.001                                                |
[...]

+-----------------------------+-------------------------------------------------------------------------------+
| MBC Objective               | MBC Behavior                                                                  |
|-----------------------------+-------------------------------------------------------------------------------|
| COLLECTION                  | Keylogging::Application Hook [F0002.001]                                      |
|                             | K

### recon: Question 13 - Using `capa`, what is the MITRE ID of the DISCOVERY technique used by `malbuster_4`?

Found it! Answer: T1083

**Expected:** ubuntu@ip-10-10-8-127:~/Desktop/Samples$ capa malbuster_4
[...]
+------------------------+------------------------------------------------------------------------------------+
| ATT&CK Tactic          | ATT&CK Technique                                                                   |
|------------------------+------------------------------------------------------------------------------------|
| DISCOVERY              | File and Directory Discovery T1083                                                 |
+------------------------+------------------------------------------------------------------------------------+
[...]

### analysis: Question 14 - Which binary contains the string GodMode?

In this question, we can use Linux command strings and grep: Answer: malbuster_2

```bash
ubuntu@ip-10-10-8-127:~/Desktop/Samples$ strings malbuster_2 | grep -i 'GodMode'
get_GodMode
set_GodMode
GodMode
```

### analysis: Question 15 - Which binary contains the string **Mozilla/4.0 (compatible; MSIE 6.0; Windows NT 5.1; SV1)**?

Answer: malbuster_1

```bash
ubuntu@ip-10-10-8-127:~/Desktop/Samples$ strings malbuster_1 | grep -i 'Mozilla/4.0 (compatible; MSIE 6.0; Windows NT 5.1; SV1)'
Mozilla/4.0 (compatible; MSIE 6.0; Windows NT 5.1; SV1)
```

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `TryHackMe/MalBuster/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/TryHackMe/MalBuster/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
