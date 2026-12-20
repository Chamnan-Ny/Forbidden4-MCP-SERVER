# Ciphercase 2026

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2FBECDFAEA9A614A`
> Repository: url/writeups-cyscomvit-com-8745ef6457
> Original path: https://writeups.cyscomvit.com/writeups/Ciphercase_2026/
> Source: https://writeups.cyscomvit.com/writeups/Ciphercase_2026/
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Ciphercase 2026.html
**Difficulty:** 

## Description

First, extract the provided Operation_Kingpin.zip archive: 1 unzip Operation_Kingpin.zip The extracted directory contains: README.txtmadrigal_vault.zipburner_phone.txt

## Concept

The challenge is built around a three-part authentication failure.

## Objective

Reproduce the documented solution for Ciphercase 2026 and recover the flag.

## Prerequisites

- Connecting to the service gives us an interactive menu: 1 2 3 4 5 6 7 8 9 10 ╔══════════════════════════════════════════╗ ║ CURVEEXCHANGE KEY AGREEMENT ║ ╚══════════════════════════════════════════╝ [1] View curve parameters [2] Request server public key [3] Submit client public point [4] Derive shared secret (key confirmation) [5] Get encrypted flag [6] Exit Selecting option [1] reveals the curve

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 3. Reversing `labcheck` — the sealing phrase

## Tools

burpsuite, curl, netcat, python, gdb, objdump, strings, file, binwalk, exiftool, steghide, zsteg, wireshark, tshark, john, openssl

## Phases

### analysis: 3. Reversing `labcheck` — the sealing phrase

labcheck is the “QA gate”: feed it a phrase and it prints *Calibration accepted.* or *rejected*. Disassembly (objdump -d -M intel) of main (at 0x4010a0) shows the validation: So the accepted format is: 1 XXXXXXXX$B##### (7 × [A-Z0-9], '$', 'B', 5 × digits) → “menu token before the batch stamp, joined by $” → TOKEN$B30852. The current special is POLLOS7, and trying the four candidates: 1 2 3 4 POLLOS7$B30852 -> Calibration accepted. ✅ FAMILIA2$B30852 -> Calibration rejected. VEGGIE4$B30852 -> Cal

```asm
40111b: call  strlen@plt
401120: cmp   rax,0xe          ; length must be 14
401124: jne   401272           ; -> rejected
40112a: cmp   BYTE PTR [rsp+0x67],0x24   ; char[7] must be '$'
401160: cmp   BYTE PTR [rsp+0x68],0x42   ; char[8] must be 'B'
; chars[0..6] must each be A-Z or 0-9
401140: movzx edx,BYTE PTR [rax]
401143: lea   ecx,[rdx-0x41]   ; 'A'
401146: cmp   cl,0x19          ; <= 'Z' ?
40114b: sub   edx,0x30         ; else '0'
40114e: cmp   dl,0x9           ; <= '9' ?
; chars[9..13] must be digits
401170: movzx eax,BYTE PTR [rbx+rdx*1]
401174: sub   eax,0x30
401177: cmp   al,0x9
```

**Expected:** shows the validation: So the accepted format is: 1 XXXXXXXX$B##### (7 × [A-Z0-9], '$', 'B', 5 × digits) → “menu token before the batch stamp, joined by $” → TOKEN$B30852.

## Lessons Learned

- perform exact redirect URI matching against a server-side allowlist;reject URLs containing unexpected userinfo components;avoid substring or prefix-based hostname validation;treat privileged link-review systems as security-sensitive browser automation;bind authorization requests as tightly as possib

## Source

- Repository: `url/writeups-cyscomvit-com-8745ef6457`
- Path: `https://writeups.cyscomvit.com/writeups/Ciphercase_2026/`
- Commit: ``
- URL: https://writeups.cyscomvit.com/writeups/Ciphercase_2026/

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
