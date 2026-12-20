---
id: challenge-velociraptor-8a7b8c
name: Velociraptor
description: Velociraptor In this room, we will explore Rapid7's newly acquired tool known as Velociraptor. Per the official Velociraptor documentation, "_Velociraptor is a unique, advanced open-source endpoint monitoring, digital forensic and cyber response platform._ _It was developed by Digital Forensic and Incident Response (DFIR) professionals who needed a powerful and efficient way to hunt for specific artifacts and monitor activities across fleets of endpoints. Velociraptor provides you with the ability to more effectively respond to a wide range of digital forensic and cyber incident response inves
category: web
triggers: [velociraptor, general, unknown]
tools: [file, dig]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: jesusgavancho-tryhackme-and-hackthebox-d6034effca32
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Velociraptor

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-tryhackme-and-hackthebox-d6034effca32.json` (`TECH-0F67E50830D3C67F`)
**Source validation:** `imported`

## When to use

- Velociraptor
- general
- Unknown

## Steps

### 1. Deployment

Deploying Velociraptor Velociraptor is unique because the Velociraptor executable can act as a server or a client and it can run on Windows, Linux, and MacOS. Velociraptor is also compatible with cloud file systems, such as Amazon EFS and Google Filestore. Velociraptor can be deployed across thousands, even tens of thousands, client endpoints and runs surprisingly well for an open-source product. In this task, we will NOT go into detail about how to deploy Velociraptor as a server and agent arch

**Expected:** tryhackme@THM-VELOCIRAPTOR:~$ ./velociraptor-v0.5.8-linux-amd64 --config velociraptor.config.yaml frontend -v [INFO] 2022-05-17T15:39:57-07:00 _ __ __ _ __ [INFO] 2022-05-17T15:39:57-07:00 | | / /__ / /___ _____(_)________ _____ / /_____ _____ [INFO] 2022-05-17T15:39:57-07:00 | | / / _ \/ / __ \/ ___/ / ___/ __ `/ __ \/ __/ __ \/ ___/ [INFO] 2022-05-17T15:39:57-07:00 | |/ / __/ / /_/ / /__/ / / / /_/ / /_/ / /_/ /_/ / / [INFO] 2022-05-17T15:39:57-07:00 |___/\___/_/\____/\___/_/_/ \__,_/ .___/\__

### 2. Interacting with client machines

Inspecting Clients If you didn't notice, some links are grayed out when you first log into Velociraptor. See below. These links are specific to client endpoints and will become active once the analyst interacts with these endpoints within the Velociraptor UI. Let's add a client to Velociraptor. Remember, since the attached VM is running Windows Subsystem for Linux (WSL), the Velociraptor server is running in Ubuntu, but the client will be Windows. Run the commands for 'Add Windows as a client (C

**Expected:** c:\Program Files> velociraptor-v0.5.8-windows-amd64.exe --config velociraptor.config.yaml client -v [INFO] 2022-03-31T05:47:36-07:00 _ __ __ _ __ [INFO] 2022-03-31T05:47:36-07:00 | | / /__ / /___ _____(_)________ _____ / /_____ _____ [INFO] 2022-03-31T05:47:36-07:00 | | / / _ \/ / __ \/ ___/ / ___/ __ `/ __ \/ __/ __ \/ ___/ [INFO] 2022-03-31T05:47:36-07:00 | |/ / __/ / /_/ / /__/ / / / /_/ / /_/ / /_/ /_/ / / [INFO] 2022-03-31T05:47:36-07:00 |___/\___/_/\____/\___/_/_/ \__,_/ .___/\__/\____/_/ 

### 3. Hunt for a nightmare

Hunt for a nightmare Terminate the previous virtual machine and spawn the virtual machine attached to this task. Objective: Use Velociraptor to create an artifact to detect the PrintNightmare vulnerability! Luckily there is an artifact entry in the Artifact Exchange. To avoid just copy/pasting the artifact, you will need to construct a very simple VQL query. Below are steps to construct your VQL query to find the DLL: The Select clause, the column accessors should be fullpath (concatenate C:/ to Documented artifact: **Skeleton Query:** SELECT "C:/" + FullPath AS Full_Path,FileName AS File_Name,parse_pe(file="C:/" + FullPath) AS PE FROM parse_mft(filename="C:/$MFT", accessor="ntfs") WHERE NOT IsDir AND FullPath =~ "Windows/System32/spool/drivers" AND PE

**Expected:** returned.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
