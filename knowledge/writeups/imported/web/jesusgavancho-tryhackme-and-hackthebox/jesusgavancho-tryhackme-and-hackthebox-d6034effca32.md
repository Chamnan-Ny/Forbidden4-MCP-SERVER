# Velociraptor

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0F67E50830D3C67F`
> Repository: jesusgavancho/TryHackMe_and_HackTheBox
> Original path: Velociraptor.md
> Source: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Velociraptor.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Velociraptor In this room, we will explore Rapid7's newly acquired tool known as Velociraptor. Per the official Velociraptor documentation, "_Velociraptor is a unique, advanced open-source endpoint monitoring, digital forensic and cyber response platform._ _It was developed by Digital Forensic and Incident Response (DFIR) professionals who needed a powerful and efficient way to hunt for specific artifacts and monitor activities across fleets of endpoints. Velociraptor provides you with the ability to more effectively respond to a wide range of digital forensic and cyber incident response investigations and data breaches_". This tool was created by Mike Cohen, a former Google employee who wor

## Concept

Forensic Analysis Per the documentation, "_VQL is not useful without a good set of plugins that make DFIR work possible. Velociraptor’s strength lies in the wide array of VQL plugins and functions that are geared towards making DFIR investigations and detections effective_". There is a lot of information to cover here regarding VQL plugins. This task aims to give you enough information regarding these plugins so you can construct your VQL query to hunt for artifacts of a popular exploit known as Printnightmare. At the date of the entry of this content, below are the categories surrounding forensic analysis: Searching Filenames Searching Content NTFS Analysis Binary Parsing Evidence of Execut

## Objective

Reproduce the documented solution for Velociraptor and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Deployment
- Interacting with client machines
- Hunt for a nightmare

## Tools

file, dig

## Phases

### analysis: Deployment

Deploying Velociraptor Velociraptor is unique because the Velociraptor executable can act as a server or a client and it can run on Windows, Linux, and MacOS. Velociraptor is also compatible with cloud file systems, such as Amazon EFS and Google Filestore. Velociraptor can be deployed across thousands, even tens of thousands, client endpoints and runs surprisingly well for an open-source product. In this task, we will NOT go into detail about how to deploy Velociraptor as a server and agent arch

**Expected:** tryhackme@THM-VELOCIRAPTOR:~$ ./velociraptor-v0.5.8-linux-amd64 --config velociraptor.config.yaml frontend -v
[INFO] 2022-05-17T15:39:57-07:00  _    __     __           _                  __
[INFO] 2022-05-17T15:39:57-07:00 | |  / /__  / /___  _____(_)________ _____  / /_____  _____
[INFO] 2022-05-17T15:39:57-07:00 | | / / _ \/ / __ \/ ___/ / ___/ __ `/ __ \/ __/ __ \/ ___/
[INFO] 2022-05-17T15:39:57-07:00 | |/ /  __/ / /_/ / /__/ / /  / /_/ / /_/ / /_/ /_/ / /
[INFO] 2022-05-17T15:39:57-07:00 |___/\___/_/\____/\___/_/_/   \__,_/ .___/\__/\____/_/
[INFO] 2022-05-17T15:39:57-07:00                                   /_/
[INFO] 2022-05-17T15:39:57-07:00 Digging deeper!                  https://www.velocidex.com
[INFO] 2022-05-17T15:39:57-07:00 This is Velociraptor 0.5.8 built on 2021-04-11T22:09:54Z (e468f54c)
[INFO] 2022-05-17T15:39:57-07:00 Loading config from file velociraptor.config.yaml
[INFO] 2022-05-17T15:39:57-07:00 Starting Frontend. {"build_time":"2021-04-11T22:09:54Z","commit":"

### analysis: Interacting with client machines

Inspecting Clients If you didn't notice, some links are grayed out when you first log into Velociraptor. See below. These links are specific to client endpoints and will become active once the analyst interacts with these endpoints within the Velociraptor UI. Let's add a client to Velociraptor. Remember, since the attached VM is running Windows Subsystem for Linux (WSL), the Velociraptor server is running in Ubuntu, but the client will be Windows. Run the commands for 'Add Windows as a client (C

**Expected:** c:\Program Files> velociraptor-v0.5.8-windows-amd64.exe --config velociraptor.config.yaml client -v
[INFO] 2022-03-31T05:47:36-07:00  _    __     __           _                  __
[INFO] 2022-03-31T05:47:36-07:00 | |  / /__  / /___  _____(_)________ _____  / /_____  _____
[INFO] 2022-03-31T05:47:36-07:00 | | / / _ \/ / __ \/ ___/ / ___/ __ `/ __ \/ __/ __ \/ ___/
[INFO] 2022-03-31T05:47:36-07:00 | |/ /  __/ / /_/ / /__/ / /  / /_/ / /_/ / /_/ /_/ / /
[INFO] 2022-03-31T05:47:36-07:00 |___/\___/_/\____/\___/_/_/   \__,_/ .___/\__/\____/_/
[INFO] 2022-03-31T05:47:36-07:00                                   /_/
[INFO] 2022-03-31T05:47:36-07:00 Digging deeper!                  https://www.velocidex.com
[INFO] 2022-03-31T05:47:36-07:00 This is Velociraptor 0.5.8 built on 2021-04-11T22:11:10Z (e468f54c)
[INFO] 2022-03-31T05:47:36-07:00 Loading config from file velociraptor.config.yaml
Generating new private key....
[INFO] 2022-03-31T05:47:36-07:00 Setting temp directory to C:\Program Files\Ve

### analysis: Hunt for a nightmare

Hunt for a nightmare Terminate the previous virtual machine and spawn the virtual machine attached to this task. Objective: Use Velociraptor to create an artifact to detect the PrintNightmare vulnerability! Luckily there is an artifact entry in the Artifact Exchange. To avoid just copy/pasting the artifact, you will need to construct a very simple VQL query. Below are steps to construct your VQL query to find the DLL: The Select clause, the column accessors should be fullpath (concatenate C:/ to

Documented artifact:
**Skeleton Query:**

SELECT "C:/" + FullPath AS Full_Path,FileName AS File_Name,parse_pe(file="C:/" + FullPath) AS PE
FROM parse_mft(filename="C:/$MFT", accessor="ntfs")
WHERE NOT IsDir 
AND FullPath =~ "Windows/System32/spool/drivers" 
AND PE

**Expected:** returned.

## Source

- Repository: `jesusgavancho/TryHackMe_and_HackTheBox`
- Path: `Velociraptor.md`
- Commit: `79a1966038832fba66dd39cfa0d8a08622530192`
- URL: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Velociraptor.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
