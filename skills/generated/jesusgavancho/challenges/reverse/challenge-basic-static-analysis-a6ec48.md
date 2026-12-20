---
id: challenge-basic-static-analysis-a6ec48
name: Basic Static Analysis
description: Learn basic malware analysis techniques without running the malware.
category: reverse
triggers: [basic static analysis, decompilation, unknown, basic, static, analysis]
tools: [strings, file, cyberchef, dig]
artifacts: [.txt]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-tryhackme-and-hackthebox-7b7458269796
source_type: challenge
version: 1.0.0
level: technique
depends_on: [reverse-category-overview]
references: [skill:reverse-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Basic Static Analysis

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-tryhackme-and-hackthebox-7b7458269796.json` (`TECH-BC19EC791D02268E`)
**Source validation:** `imported`

## When to use

- Basic Static Analysis
- decompilation
- Unknown

## Steps

### 1. REMnux:

REMnux stands for Reverse Engineering Malware Linux. It is a Linux-based malware analysis distribution created by Lenny Zeltser in 2010. Later on, more people joined the team to improve upon the distribution. Like the FLARE VM, it includes some of the most popular reverse engineering and malware analysis tools pre-installed. It helps the analysts save time that would otherwise be spent in identifying, searching for, and installing the required tools. Details like installation and documentation c Documented artifact: https://docs.remnux.org/install-distro/get-virtual-appliance Reverse Engineering Malware Linux I've downloaded it Remnux (just follow steps) Username: `remnux` Password=<REDACTED_SECRET> FLARE VM is a Windows-based VM (I don't have much space)

**Expected:** Show Split View button at the top-right of the page.

### 2. Obfuscated strings:

Searching for strings often proves one of the most effective first steps in malware analysis. As seen in the case of Wannacry, effective use of string search can often disrupt malware propagation and infection. The malware authors know this and don't want a simple string search to thwart their malicious activities. Therefore, they deploy techniques to obfuscate strings in their malware. Malware authors use several techniques to obfuscate the key parts of their code. These techniques often render Documented artifact: Microsoft Windows [Version 10.0.17763.737] (c) 2018 Microsoft Corporation. All rights reserved. FLARE Tue 02/14/2023 16:22:49.97 C:\Users\Administrator>cd C:\Users\Administrator\Desktop\mal FLARE Tue 02/14/2023 16:23:00.08 C:\Users\Administrator\Desktop\mal>dir Volume in drive C has no label. Volume Serial Number is 0EBE-2DEE Directory of C:\Users\Administrator\Desktop\mal 09/13/2022 06:40 AM . 09/13/2022 06:40 AM .. 09/04/2022 05:54 AM 296,448 1 07/27/2021 07:50 PM 35,408 

### 3. Fuzzy hashes/SSDEEP:

Another way to identify similar malware is through fuzzy hashes. A fuzzy hash is a Context Triggered Piecewise Hash (CTPH). This hash is calculated by dividing a file into pieces and calculating the hashes of the different pieces. This method creates multiple inputs with similar sequences of bytes, even though the whole file might be different. More information on SSDEEP can be found on this link. Multiple utilities can be used in the attached VM to calculate ssdeep, like CyberChef. However, the Documented artifact: C:\Users\Administrator\Desktop>ssdeep-2.14.1\ssdeep.exe -h ssdeep version 2.14.1 by Jesse Kornblum and the ssdeep Project For copyright information, see man page or README.TXT. Usage: ssdeep [-m file] [-k file] [-dpgvrsblcxa] [-t val] [-h|-V] [FILES] -m - Match FILES against known hashes in file -k - Match signatures in FILES against signatures in file -d - Directory mode, compare all files in a directory -p - Pretty matching mode. Similar to -d but includes all matches -g 

**Expected:** shows the help menu of the utility.

### 4. Fuzzy hashes/SSDEEP: (command 2)

Another way to identify similar malware is through fuzzy hashes. A fuzzy hash is a Context Triggered Piecewise Hash (CTPH). This hash is calculated by dividing a file into pieces and calculating the hashes of the different pieces. This method creates multiple inputs with similar sequences of bytes, even though the whole file might be different. More information on SSDEEP can be found on this link. Multiple utilities can be used in the attached VM to calculate ssdeep, like CyberChef. However, the Documented artifact: C:\Users\Administrator\Desktop>ssdeep-2.14.1\ssdeep.exe mal\* ssdeep,1.1--blocksize:hash:hash,filename 3072:C3twbyJdvGwRCf/swDQheOAmN4hMRl37G:8EacOAmN6C,"C:\Users\Administrator\Desktop\mal\1" 768:fMjB/JpMfHDWqpuXDvod3UmQmv4acY2GS2C9xjwhU:UFQlpSDvoJrbvUfGS2q,"C:\Users\Administrator\Desktop\mal\2" 1536:C3tvICAqw8IKVn2wJk0c8PoYJvGwRCwAL6pILgl7vBIQtCnDkbZ3eOAmV2u4hnnM:C3twbyJdvGwRCf/swDQheOAmN4hM,"C:\Users\Administrator\Desktop\mal\3" 24576:u7DtlSDAlZvEFZhbS7buPPcedeHP5XLnkO3hG

**Expected:** shows the help menu of the utility.

### 5. Fuzzy hashes/SSDEEP: (command 3)

Another way to identify similar malware is through fuzzy hashes. A fuzzy hash is a Context Triggered Piecewise Hash (CTPH). This hash is calculated by dividing a file into pieces and calculating the hashes of the different pieces. This method creates multiple inputs with similar sequences of bytes, even though the whole file might be different. More information on SSDEEP can be found on this link. Multiple utilities can be used in the attached VM to calculate ssdeep, like CyberChef. However, the Documented artifact: C:\Users\Administrator\Desktop>ssdeep-2.14.1\ssdeep -l -r -d Incoming Outgoing Trash Outgoing/Corporate Espionage/Our Budget.doc matches Incoming/Budget 2007.doc (99) Outgoing/Personnel Mayhem/Your Buddy Makes More Than You.doc matches Incoming/Salaries.doc (45) Trash/DO NOT DISTRIBUTE.doc matches Outgoing/Plan for Hostile Takeover.doc (88) FLARE Sun 09/18/2022 17:41:12.38 C:\Users\Administrator\Desktop>

**Expected:** shows the help menu of the utility.

### 6. Capa:

Capa is another open-source tool created by Mandiant. This tool helps identify the capabilities found in a PE file. Capa reads the files and tries to identify the behavior of the file based on signatures such as imports, strings, mutexes, and other artifacts present in the file. For further detail into the background of Capa, we can visit its Github page or Mandiant's blog post introducing Capa. Using Capa is simple. On the command prompt, we just point capa to the file we want to run it against Documented artifact: C:\Users\Administrator\Desktop>capa -h usage: capa.exe [-h] [--version] [-v] [-vv] [-d] [-q] [--color {auto,always,never}] [-f {auto,pe,sc32,sc64,freeze}] [-b {vivisect,smda}] [-r RULES] [-t TAG] [-j] sample The FLARE team's open-source tool to identify capabilities in executable files. positional arguments: sample path to sample to analyze optional arguments: -h, --help show this help message and exit --version show program's version number and exit -v, --verbose enable ve

**Expected:** shows detailed options.

### 7. Capa: (command 2)

Capa is another open-source tool created by Mandiant. This tool helps identify the capabilities found in a PE file. Capa reads the files and tries to identify the behavior of the file based on signatures such as imports, strings, mutexes, and other artifacts present in the file. For further detail into the background of Capa, we can visit its Github page or Mandiant's blog post introducing Capa. Using Capa is simple. On the command prompt, we just point capa to the file we want to run it against Documented artifact: C:\Users\Administrator\Desktop>capa mal\1 loading : 100%|████████████████████████████████████████████████████████████| 485/485 [00:00<00:00, 1552.05 rules/s] matching: 100%|██████████████████████████████████████████████████████████████| 288/288 [00:12<00:00, 22.23 functions/s] +------------------------+------------------------------------------------------------------------------------+ | md5 | 6548eec09f4d8bc6514bee3e5452541c | | sha1 | 7be46c62d975949fdd6777530940cf6435e8

**Expected:** shows detailed options.

### 8. Capa: (command 3)

Capa is another open-source tool created by Mandiant. This tool helps identify the capabilities found in a PE file. Capa reads the files and tries to identify the behavior of the file based on signatures such as imports, strings, mutexes, and other artifacts present in the file. For further detail into the background of Capa, we can visit its Github page or Mandiant's blog post introducing Capa. Using Capa is simple. On the command prompt, we just point capa to the file we want to run it against Documented artifact: C:\Users\Administrator\Desktop>capa mal\4 loading : 100%|██████████████████████████████████████████████████████████████████| 485/485 [00:00<00:00, 1724.49 rules/s] matching: 100%|██████████████████████████████████████████████████████████████| 7123/7123 [02:00<00:00, 58.95 functions/s] +------------------------+------------------------------------------------------------------------------------+ | md5 | 6b9fed8d4830b8e6553bee3e79bc6181 | | sha1 | 5100440948af36c5fcfe56234b54

**Expected:** shows detailed options.

### 9. Identifying Packed Executables:

As we have seen so far, static analysis bares a lot of information that can be used against the malware. Malware authors understand this as a problem. Therefore, they often go to great lengths to thwart analysis. One of the ways they can do this is by packing the original sample inside a shell-type code that obfuscates the properties of the actual malware sample. This technique is called packing, and the resultant PE file is called a packed PE file. Packing greatly reduces the effectiveness of s

**Expected:** rpcrt4.dll,x,implicit,1,Remote Procedure Call Runtime

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
