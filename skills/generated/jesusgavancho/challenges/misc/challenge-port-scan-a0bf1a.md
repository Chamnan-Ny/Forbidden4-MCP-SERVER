---
id: challenge-port-scan-a0bf1a
name: Port scan (8b594f)
description: During this range, I realized that my certipy-ad version was too low, which caused some inaccurate problems when scanning and collecting information. However, I haven't updated this system for a long time, and then a problem occurred that the public key verification of sudo apt update failed. If you also have this problem, please refer to the official link: In addition, we must always remember that in a domain environment, the time zone of the local machine should always be kept consistent with the time zone of the domain control server. Otherwise, we will not be able to obtain the TGT ticket 
category: misc
triggers: [port scan, ai_prompt_injection, ctf 11, port, scan]
tools: [nmap, python, file, john, smbclient, responder, evil-winrm]
artifacts: [.zip, .pdf]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-ctf11-16c45da350fc
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
optional_tools: [bloodhound]
---
# Port scan

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-ctf11-16c45da350fc.json` (`TECH-3FB38AF2CAFDB18F`)
**Source validation:** `imported`

## When to use

- Port scan
- ai_prompt_injection
- CTF 11

## Steps

### 1. Port 445 SMB

I would prefer to start with smb service because we have known the credit Let's check it by smbmap and smbclient Let's enumerate them manually Let's check what information from this pdf. There are a few vulners here and we can check them one by one. The most interesting one is CVE-2025-24071 CVE-2025-24071: NTLM Hash Leak via RAR/ZIP Extraction and .library-ms File Resources There are poc links And think about this line from smbmap: IT READ, WRITE That means we can upload files into this directo Documented artifact: ┌──(wither㉿localhost)-[~/Templates/htb-labs/Fluffy] └─$ smbclient //{target_ip}/IT -U j.fleischman Password for [WORKGROUP\j.fleischman]: Try "help" to get a list of possible commands. smb: \> ls . D 0 Sat Jul 12 03:16:54 2025 .. D 0 Sat Jul 12 03:16:54 2025 Everything-1.4.1.1026.x64 D 0 Sat Apr 19 01:08:44 2025 Everything-1.4.1.1026.x64.zip A 1827464 Sat Apr 19 01:04:05 2025 KeePass-2.58 D 0 Sat Apr 19 01:08:38 2025 KeePass-2.58.zip A 3225346 Sat Apr 19 01:03:17 2025 Upgra

**Expected:** Machine Information As is common in real life Windows pentests, you will start the Fluffy box with credentials for the following account: j.fleischman / J0elTHEM4n1990! ... ┌──(wither㉿localhost)-[~/Templates/htb-labs/Fluffy] └─$ smbmap -H {target_ip} -u 'j.fleischman' -p 'J0elTHEM4n1990!' ________ ___ ___ _______ ___ ___ __ _______ /" )|" \ /" || _ "\ |" \ /" | /""\ | __ "\ (: \___/ \ \ // |(. |_) :) \ \ // | / \ (. |__) :) \___ \ /\ \/. ||: \/ /\ \/. | /' /\ \ |: ____/ __/ \ |: \. |(| _ \ |: \.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
