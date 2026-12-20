# Threat Intel & Containment

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4656E8D08C2B401A`
> Repository: jesusgavancho/TryHackMe_and_HackTheBox
> Original path: Threat Intel & Containment.md
> Source: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Threat%20Intel%20&%20Containment.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** Unknown
**Difficulty:** 

## Description

Learn what threat intelligence looks like, and some containment strategies used in the IR process.

## Concept

Learn what threat intelligence looks like, and some containment strategies used in the IR process.

## Objective

Reproduce the documented solution for Threat Intel & Containment and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Task 2 Pre-Containment
- Task 2 Pre-Containment (command 2)
- Task 6 Practical

## Tools

file, wireshark, responder

## Phases

### analysis: Task 2  Pre-Containment

This stage of the process focuses on the steps necessary to prevent an incident from having further impact. You will be looking to gather as much information as possible about the incident and the adversary. For example, collecting evidence from infrastructure such as Intrusion Detection Systems (IDS) and Security and Information Management Systems (SIEMS). This evidence will form Indicators of Compromise (IOCs). We can begin looking at our perimeter defence systems for this information. For exa

```bash
PS C:\Users\MichaelAscot\Downloads> Get-FileHash dropper.exe

Algorithm       Hash                                                                   Path
---------       ----                                                                   ----
SHA256          84BDE632C5BFD2A7FF84E579E6F7561543CA0AAD6D8E7275DAE5926BA4F561C1       C:\Users\MichaelAscot\Downlo...
```

### analysis: Task 2  Pre-Containment (command 2)

This stage of the process focuses on the steps necessary to prevent an incident from having further impact. You will be looking to gather as much information as possible about the incident and the adversary. For example, collecting evidence from infrastructure such as Intrusion Detection Systems (IDS) and Security and Information Management Systems (SIEMS). This evidence will form Indicators of Compromise (IOCs). We can begin looking at our perimeter defence systems for this information. For exa

Documented artifact:
ubuntu@tryhackme:~$ sha256sum dropper.exe
84BDE632C5BFD2A7FF84E579E6F7561543CA0AAD6D8E7275DAE5926BA4F561C1  dropper.exe

https://www.virustotal.com/gui/file/84bde632c5bfd2a7ff84e579e6f7561543ca0aad6d8e7275dae5926ba4f561c1/community

### analysis: Task 6  Practical

Start Machine Deploy the machine attached to the task by clicking the green "Start Machine" button within this task. The machine will start in a split-screen view. In case the VM is not visible, use the blue Show Split View button at the top-right of the page. A packet capture of the incident has been provided for you and is located on the Desktop. Your task is to analyse the packet capture for threat intelligence to solve the questions below. Answer the questions below What is the IP address of

**Expected:** GET /dropper.exe HTTP/1.1
Host: {target_ip}
Connection: keep-alive
Upgrade-Insecure-Requests: 1
User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/{target_ip} Safari/537.36 Edg/114.0.1823.67
Accept: text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7
Accept-Encoding: gzip, deflate
Accept-Language: en-US,en;q=0.9
If-None-Match: "64b546ee-bc30"
If-Modified-Since: Mon, 17 Jul 2023 13:49:34 GMT

HTTP/1.1 304 Not Modified
Server: nginx/1.18.0 (Ubuntu)
Date: Mon, 17 Jul 2023 14:00:39 GMT
Last-Modified: Mon, 17 Jul 2023 13:49:34 GMT
Connection: keep-alive
ETag: "64b546ee-bc30"

ubuntu@thm-threatintel:~$ cd Desktop/
ubuntu@thm-threatintel:~/Desktop$ ls
dropper.exe  mate-terminal.desktop  packetcapture.pcapng  wireshark.desktop
ubuntu@thm-threatintel:~/Desktop$ file dropper.exe 
dropper.exe: ELF 64-bit LSB shared object, x86-64, version 1 (SYSV), dynamically linked, interpret

## Source

- Repository: `jesusgavancho/TryHackMe_and_HackTheBox`
- Path: `Threat Intel & Containment.md`
- Commit: `79a1966038832fba66dd39cfa0d8a08622530192`
- URL: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Threat%20Intel%20&%20Containment.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
