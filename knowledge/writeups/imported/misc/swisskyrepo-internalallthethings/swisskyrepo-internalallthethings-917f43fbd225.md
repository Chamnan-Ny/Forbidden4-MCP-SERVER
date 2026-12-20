# Hash - Capture and Cracking

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AC76EAEF5E4F9137`
> Repository: swisskyrepo/InternalAllTheThings
> Original path: docs/active-directory/hash-capture.md
> Source: https://github.com/swisskyrepo/InternalAllTheThings/blob/203bb0c0b290bf7c9158c32d43523b8d66f292c1/docs/active-directory/hash-capture.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `ai_prompt_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

All hashes are not born equals, LM hash (LAN Manager hash) is an obsolete Windows password-hashing format. Here are the steps to reproduce the LM hashing method. 1. Convert the password to uppercase. 2. Pad or truncate it to exactly 14 characters. 3. Split it into two independent 7-character halves. 4. Convert each half into a DES key. 5. Use each key to encrypt the fixed string. 6. Concatenate the two 8-byte results. LM hash can be cracked easily.

## Concept

All hashes are not born equals, LM hash (LAN Manager hash) is an obsolete Windows password-hashing format. Here are the steps to reproduce the LM hashing method. 1. Convert the password to uppercase. 2. Pad or truncate it to exactly 14 characters. 3. Split it into two independent 7-character halves. 4. Convert each half into a DES key. 5. Use each key to encrypt the fixed string. 6. Concatenate the two 8-byte results. LM hash can be cracked easily.

## Objective

Reproduce the documented solution for Hash - Capture and Cracking and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- LmCompatibilityLevel
- Capturing and cracking Net-NTLMv2/NTLMv2 hashes

## Tools

file, hashcat, john, responder

## Phases

### analysis: LmCompatibilityLevel

LmCompatibilityLevel is a Windows security setting that determines the level of authentication protocol used between computers. It specifies how Windows handles NTLM and LAN Manager (LM) authentication protocols, impacting how passwords are stored and how authentication requests are processed. The level can range from 0 to 5, with higher levels generally providing more secure authentication methods. Level 0 - Send LM and NTLM response; never use NTLM 2 session security. Clients use LM and NTLM a

```bash
reg query HKLM\SYSTEM\CurrentControlSet\Control\Lsa /v lmcompatibilitylevel
```

### analysis: Capturing and cracking Net-NTLMv2/NTLMv2 hashes

If any user in the network tries to access a machine and mistype the IP or the name, Responder will answer for it and ask for the NTLMv2 hash to access the resource. Responder will poison LLMNR, MDNS and NETBIOS requests on the network. lgandx/Responder sudo ./Responder.py -I eth0 -wfrd -P -v Kevin-Robertson/Inveigh .\inveighzero.exe -FileOutput Y -NBNS Y -mDNS Y -Proxy Y -MachineAccounts Y -DHCPv6 Y -LLMNRv6 Y [-Elevated N] EmpireProject/Invoke-Inveigh.ps1 Invoke-Inveigh [-IP '{target_ip}'] -Co

```bash
john --format=netntlmv2 hash.txt
hashcat -m 5600 -a 3 hash.txt
```

**Expected:** Output Y -NBNS Y -mDNS Y -Proxy Y -MachineAccounts Y -DHCPv6 Y -LLMNRv6 Y [-Elevated N] EmpireProject/Invoke-Inveigh.

## Source

- Repository: `swisskyrepo/InternalAllTheThings`
- Path: `docs/active-directory/hash-capture.md`
- Commit: `203bb0c0b290bf7c9158c32d43523b8d66f292c1`
- URL: https://github.com/swisskyrepo/InternalAllTheThings/blob/203bb0c0b290bf7c9158c32d43523b8d66f292c1/docs/active-directory/hash-capture.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
