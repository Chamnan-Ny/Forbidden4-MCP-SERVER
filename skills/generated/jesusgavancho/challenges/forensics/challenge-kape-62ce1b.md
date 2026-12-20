---
id: challenge-kape-62ce1b
name: KAPE
description: In the Windows Forensics 1 and Windows Forensics 2 rooms, we learned about the different artifacts which store information about a user's activity on a system. We also learned where those artifacts are located and how they can be accessed and interpreted. However, we did all that manually. In many cases, a forensic investigator doesn't have the luxury to perform manual analysis, which can be time-consuming. In such scenarios, it is helpful to have some tools help in automating the evidence collection, sanitization, and processing part.
category: forensics
triggers: [kape, registry_analysis, unknown]
tools: [file, smbclient]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-tryhackme-and-hackthebox-a9d94f9fc4b6
source_type: challenge
version: 1.0.0
level: technique
depends_on: [forensics-category-overview]
references: [skill:forensics-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# KAPE

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-tryhackme-and-hackthebox-a9d94f9fc4b6.json` (`TECH-E6864F68B30AB07D`)
**Source validation:** `imported`

## When to use

- KAPE
- registry_analysis
- Unknown

## Steps

### 1. KAPE GUI

Now that we have learned about the different components of KAPE let's take it for a test drive. In the attached VM, double-click to open the gkape.exe file. You will see the following Window: Tip: If the Window is not correctly visible in the split-screen, you can open it in a full browser tab by clicking this button: Here you can see that there are different options, but most are disabled. To collect Targets We will go ahead by enabling the Use Target Options checkbox. This will enable the opti Documented artifact: KAPE version {target_ip} Author: Eric Zimmerman (kape@kroll.com) KAPE directory: D:\KAPE Command line: --tsource C: --tdest C:\Users\Umair\Desktop\kape --target KapeTriage --mdest C:\Users\Umair\Desktop\4n6-2 --module !EZParser --gui System info: Machine name: UMAIR-THINKBOOK, 64-bit: True, User: Umair OS: Windows10 (10.0.22000) Using Target operations Found 14 targets. Expanding targets to file list... Target 'ApplicationEvents' with Id '2da16dbf-ea47-448e-a00f-fc442c3109b

**Expected:** shown above.

### 2. KAPE GUI (command 2)

Now that we have learned about the different components of KAPE let's take it for a test drive. In the attached VM, double-click to open the gkape.exe file. You will see the following Window: Tip: If the Window is not correctly visible in the split-screen, you can open it in a full browser tab by clicking this button: Here you can see that there are different options, but most are disabled. To collect Targets We will go ahead by enabling the Use Target Options checkbox. This will enable the opti Documented artifact: KAPE version {target_ip} Author: Eric Zimmerman (kape@kroll.com) KAPE directory: C:\Users\THM-4n6\Desktop\KAPE Command line: --tsource C: --tdest C:\Users\THM-4n6\Desktop\KAPE --target KapeTriage --mdest C:\Users\THM-4n6\Desktop --module !EZParser --gui System info: Machine name: THM-4N6, 64-bit: True, User: THM-4n6 OS: Windows10 (10.0.19044) Using Target operations Found 14 targets. Expanding targets to file list... Target 'ApplicationEvents' with Id '2da16dbf-ea47-448e-a0

**Expected:** shown above.

### 3. KAPE CLI

Though we used the GUI in the previous task, KAPE is a command-line tool. Therefore, it is pertinent to know how to use KAPE through the command line to make full use of it. For a list of all the different switches that can be used with KAPE, open an elevated PowerShell (Run As Administrator), go to the path where the KAPE binary is located, and type kape.exe. You will see something like this as an output. Administrator: Command Prompt We can see from the above screenshot that while collecting T Documented artifact: D:\KAPE>kape.exe KAPE version {target_ip} Author: Eric Zimmerman (kape@kroll.com) tsource Target source drive to copy files from (C, D:, or F:\ for example) target Target configuration to use tdest Destination directory to copy files to. If --vhdx, --vhd or --zip is set, files will end up in VHD(X) container or zip file tlist List available Targets. Use . for Targets directory or name of subdirectory under Targets. tdetail Dump Target file details tflush Delete all files in

**Expected:** output.

### 4. **Batch Mode:**

﻿KAPE can also be run in batch mode. What this means is that we can provide a list of commands for KAPE to run in a file named _kape.cli. Then we keep this file in the directory containing the KAPE binary. When kape.exe is executed as an administrator, it checks if there is _kape.cli file present in the directory. If so, it executes the commands mentioned in the cli file. This mode can be used if you need someone to run KAPE for you, you will keep all the commands in a single line, and all you n Documented artifact: C:\Users\THM-4n6\Desktop\KAPE>kape.exe KAPE version {target_ip} Author: Eric Zimmerman (kape@kroll.com) tsource Target source drive to copy files from (C, D:, or F:\ for example) target Target configuration to use tdest Destination directory to copy files to. If --vhdx, --vhd or --zip is set, files will end up in VHD(X) container or zip file tlist List available Targets. Use . for Targets directory or name of subdirectory under Targets. tdetail Dump Target file details tflu

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
