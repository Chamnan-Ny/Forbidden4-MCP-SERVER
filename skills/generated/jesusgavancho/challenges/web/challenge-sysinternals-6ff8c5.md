---
id: challenge-sysinternals-6ff8c5
name: Sysinternals
description: What are the tools known as Sysinternals? The Sysinternals tools is a compilation of over 70+ Windows-based tools. Each of the tools falls into one of the following categories: File and Disk Utilities Networking Utilities Process Utilities Security Utilities System Information Miscellaneous The Sysinternals tools and its website (sysinternals.com) were created by Mark Russinovich back in the late '90s, along with an individual named Bryce Cogswell under the company Wininternals Software. In 2006, Microsoft acquired Wininternals Software, and Mark Russinovich joined Microsoft. Today he is the C
category: web
triggers: [sysinternals, general, unknown]
tools: [strings, file, responder, whois]
artifacts: [.txt]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: jesusgavancho-tryhackme-and-hackthebox-81eb823f0f11
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Sysinternals

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-tryhackme-and-hackthebox-81eb823f0f11.json` (`TECH-63E2C98E33E340F0`)
**Source validation:** `imported`

## When to use

- Sysinternals
- general
- Unknown

## Steps

### 1. File and Disk Utilities

Each task within this room will focus on 1 or 2 tools per section (maybe more). Again, the goal is to introduce you to the Sysinternals tools, but there are far too many tools to go into each tool in depth. Sigcheck "Sigcheck is a command-line utility that shows file version number, timestamp information, and digital signature details, including certificate chains. It also includes an option to check a file’s status on VirusTotal, a site that performs automated file scanning against over 40 anti Documented artifact: C:\Users\Administrator>cd Desktop C:\Users\Administrator\Desktop>streams file.txt streams v1.60 - Reveal NTFS alternate streams. Copyright (C) 2005-2016 Mark Russinovich Sysinternals - www.sysinternals.com C:\Users\Administrator\Desktop\file.txt: :ads.txt:$DATA 26 C:\Users\Administrator\Desktop>notepad file.txt:ads.txt in notepad I am hiding in the stream.

**Expected:** shows file version number, timestamp information, and digital signature details, including certificate chains.

### 2. Networking Utilities

TCPView "TCPView is a Windows program that will show you detailed listings of all TCP and UDP endpoints on your system, including the local and remote addresses and state of TCP connections. On Windows Server 2008, Vista, and XP, TCPView also reports the name of the process that owns the endpoint. TCPView provides a more informative and conveniently presented subset of the Netstat program that ships with Windows. The TCPView download includes Tcpvcon, a command-line version with the same functio Documented artifact: C:\Users\User>whois -v {target_ip} Whois v1.21 - Domain information lookup Copyright (C) 2005-2019 Mark Russinovich Sysinternals - www.sysinternals.com The requested name is valid, but no data of the requested type was found.

**Expected:** show you detailed listings of all TCP and UDP endpoints on your system, including the local and remote addresses and state of TCP connections.

### 3. Miscellaneous

BgInfo "It automatically displays relevant information about a Windows computer on the desktop's background, such as the computer name, IP address, service pack version, and more." (official definition) This is a handy utility if you manage multiple machines. This tool, or similar tools, are typically utilized on servers. When a user RDPs into a server, the system information is displayed on the wallpaper to provide quick information about the server, such as the server's name. Refer to the Sysi Documented artifact: C:\Users\Administrator>cd C:\Tools\Sysint C:\Tools\sysint>strings .\ZoomIt.exe | findstr /i .pdb* \pard\fi-363\li720\sb120\sa120\tx720\'b7\tab updates,\par \caps\fs20 8.\tab\fs19 Entire Agreement.\b0\caps0 This agreement, and the terms for supplements, updates, Internet-based services and support services that you use, are the entire agreement for the software and support services.\par * updates, This agreement, and the terms for supplements, updates, Internet - based servi

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
