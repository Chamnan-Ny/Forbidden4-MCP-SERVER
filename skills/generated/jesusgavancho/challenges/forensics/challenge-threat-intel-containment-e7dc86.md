---
id: challenge-threat-intel-containment-e7dc86
name: Threat Intel & Containment
description: Learn what threat intelligence looks like, and some containment strategies used in the IR process.
category: forensics
triggers: [threat intel containment, network_forensics, unknown, threat, intel, containment]
tools: [file, wireshark, responder]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-tryhackme-and-hackthebox-6cc85ab8dd30
source_type: challenge
version: 1.0.0
level: technique
depends_on: [forensics-category-overview]
references: [skill:forensics-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Threat Intel & Containment

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-tryhackme-and-hackthebox-6cc85ab8dd30.json` (`TECH-4656E8D08C2B401A`)
**Source validation:** `imported`

## When to use

- Threat Intel & Containment
- network_forensics
- Unknown

## Steps

### 1. Task 2 Pre-Containment

This stage of the process focuses on the steps necessary to prevent an incident from having further impact. You will be looking to gather as much information as possible about the incident and the adversary. For example, collecting evidence from infrastructure such as Intrusion Detection Systems (IDS) and Security and Information Management Systems (SIEMS). This evidence will form Indicators of Compromise (IOCs). We can begin looking at our perimeter defence systems for this information. For exa

```bash
PS C:\Users\MichaelAscot\Downloads> Get-FileHash dropper.exe

Algorithm       Hash                                                                   Path
---------       ----                                                                   ----
SHA256          84BDE632C5BFD2A7FF84E579E6F7561543CA0AAD6D8E7275DAE5926BA4F561C1       C:\Users\MichaelAscot\Downlo...
```

### 2. Task 2 Pre-Containment (command 2)

This stage of the process focuses on the steps necessary to prevent an incident from having further impact. You will be looking to gather as much information as possible about the incident and the adversary. For example, collecting evidence from infrastructure such as Intrusion Detection Systems (IDS) and Security and Information Management Systems (SIEMS). This evidence will form Indicators of Compromise (IOCs). We can begin looking at our perimeter defence systems for this information. For exa Documented artifact: ubuntu@tryhackme:~$ sha256sum dropper.exe 84BDE632C5BFD2A7FF84E579E6F7561543CA0AAD6D8E7275DAE5926BA4F561C1 dropper.exe https://www.virustotal.com/gui/file/84bde632c5bfd2a7ff84e579e6f7561543ca0aad6d8e7275dae5926ba4f561c1/community

### 3. Task 6 Practical

Start Machine Deploy the machine attached to the task by clicking the green "Start Machine" button within this task. The machine will start in a split-screen view. In case the VM is not visible, use the blue Show Split View button at the top-right of the page. A packet capture of the incident has been provided for you and is located on the Desktop. Your task is to analyse the packet capture for threat intelligence to solve the questions below. Answer the questions below What is the IP address of

**Expected:** GET /dropper.exe HTTP/1.1 Host: {target_ip} Connection: keep-alive Upgrade-Insecure-Requests: 1 User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/{target_ip} Safari/537.36 Edg/114.0.1823.67 Accept: text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7 Accept-Encoding: gzip, deflate Accept-Language: en-US,en;q=0.9 If-None-Match: "64b546ee-bc30" If-Modified-Since: Mon, 17 Jul 20

## Placeholders to review

`SHA256`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
