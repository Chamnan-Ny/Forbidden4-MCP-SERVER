# Sysinternals

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-63E2C98E33E340F0`
> Repository: jesusgavancho/TryHackMe_and_HackTheBox
> Original path: Sysinternals.md
> Source: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Sysinternals.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

What are the tools known as Sysinternals? The Sysinternals tools is a compilation of over 70+ Windows-based tools. Each of the tools falls into one of the following categories: File and Disk Utilities Networking Utilities Process Utilities Security Utilities System Information Miscellaneous The Sysinternals tools and its website (sysinternals.com) were created by Mark Russinovich back in the late '90s, along with an individual named Bryce Cogswell under the company Wininternals Software. In 2006, Microsoft acquired Wininternals Software, and Mark Russinovich joined Microsoft. Today he is the CTO of Microsoft Azure. Mark Russinovich made headlines when he reported that Sony embedded rootkits

## Concept

What are the tools known as Sysinternals? The Sysinternals tools is a compilation of over 70+ Windows-based tools. Each of the tools falls into one of the following categories: File and Disk Utilities Networking Utilities Process Utilities Security Utilities System Information Miscellaneous The Sysinternals tools and its website (sysinternals.com) were created by Mark Russinovich back in the late '90s, along with an individual named Bryce Cogswell under the company Wininternals Software. In 2006, Microsoft acquired Wininternals Software, and Mark Russinovich joined Microsoft. Today he is the CTO of Microsoft Azure. Mark Russinovich made headlines when he reported that Sony embedded rootkits

## Objective

Reproduce the documented solution for Sysinternals and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- File and Disk Utilities
- Networking Utilities
- Miscellaneous

## Tools

strings, file, responder, whois

## Phases

### analysis: File and Disk Utilities

Each task within this room will focus on 1 or 2 tools per section (maybe more). Again, the goal is to introduce you to the Sysinternals tools, but there are far too many tools to go into each tool in depth. Sigcheck "Sigcheck is a command-line utility that shows file version number, timestamp information, and digital signature details, including certificate chains. It also includes an option to check a file’s status on VirusTotal, a site that performs automated file scanning against over 40 anti

Documented artifact:
C:\Users\Administrator>cd Desktop

C:\Users\Administrator\Desktop>streams file.txt

streams v1.60 - Reveal NTFS alternate streams.
Copyright (C) 2005-2016 Mark Russinovich
Sysinternals - www.sysinternals.com

C:\Users\Administrator\Desktop\file.txt:
         :ads.txt:$DATA 26

C:\Users\Administrator\Desktop>notepad file.txt:ads.txt

in notepad I am hiding in the stream.

**Expected:** shows file version number, timestamp information, and digital signature details, including certificate chains.

### analysis: Networking Utilities

TCPView "TCPView is a Windows program that will show you detailed listings of all TCP and UDP endpoints on your system, including the local and remote addresses and state of TCP connections. On Windows Server 2008, Vista, and XP, TCPView also reports the name of the process that owns the endpoint. TCPView provides a more informative and conveniently presented subset of the Netstat program that ships with Windows. The TCPView download includes Tcpvcon, a command-line version with the same functio

Documented artifact:
C:\Users\User>whois -v {target_ip}

Whois v1.21 - Domain information lookup
Copyright (C) 2005-2019 Mark Russinovich
Sysinternals - www.sysinternals.com

The requested name is valid, but no data of the requested type was found.

**Expected:** show you detailed listings of all TCP and UDP endpoints on your system, including the local and remote addresses and state of TCP connections.

### analysis: Miscellaneous

BgInfo "It automatically displays relevant information about a Windows computer on the desktop's background, such as the computer name, IP address, service pack version, and more." (official definition) This is a handy utility if you manage multiple machines. This tool, or similar tools, are typically utilized on servers. When a user RDPs into a server, the system information is displayed on the wallpaper to provide quick information about the server, such as the server's name. Refer to the Sysi

Documented artifact:
C:\Users\Administrator>cd C:\Tools\Sysint

C:\Tools\sysint>strings .\ZoomIt.exe | findstr /i .pdb*
\pard\fi-363\li720\sb120\sa120\tx720\'b7\tab updates,\par
\caps\fs20 8.\tab\fs19 Entire Agreement.\b0\caps0   This agreement, and the terms for supplements, updates, Internet-based services and support services that you use, are the entire agreement for the software and support services.\par
* updates,
This agreement, and the terms for supplements, updates, Internet - based services and support services that you use, are the entire agreement for the software and support services.
;T^hWak?Xbl@YcmAZdnB[eoC\fpD]gq
C:\agent\_work\112\s\Win32\Release\ZoomIt.pdb

## Source

- Repository: `jesusgavancho/TryHackMe_and_HackTheBox`
- Path: `Sysinternals.md`
- Commit: `79a1966038832fba66dd39cfa0d8a08622530192`
- URL: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Sysinternals.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
