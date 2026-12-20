---
id: challenge-trivial-flag-transfer-protocol-bb7a67
name: Trivial Flag Transfer Protocol
description: Yet again we have a packet capture file. This is because (as many of you might have guessed) this is a capture of a TFTP (Trivial File Transfer Protocol) exchange. This means that the data is exchanged in an unencrypted manner, and this is where wireshark can really come in handy. Looking through the capture is not needed, we can just extract the exchanged files! (Really neat) So just extract it all, and time to check them out.
category: forensics
triggers: [trivial flag transfer protocol, disk_forensics, unknown, trivial, flag, transfer, protocol]
tools: [netcat, file, binwalk, steghide, wireshark]
artifacts: [.txt, .bmp]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: xnomas-picoctf-2021-writeups-fb0e263d4343
source_type: challenge
version: 1.0.0
level: advanced
depends_on: [forensics-category-overview]
references: [skill:forensics-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Trivial Flag Transfer Protocol

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `xnomas-picoctf-2021-writeups-fb0e263d4343.json` (`TECH-8371E68FAB0C65CD`)
**Source validation:** `imported`

## When to use

- Trivial Flag Transfer Protocol
- disk_forensics
- Unknown

## Steps

### 1. The files

First the instructions!

```bash
cat instructions.txt
GSGCQBRFAGRAPELCGBHEGENSSVPFBJRZHFGQVFTHVFRBHESYNTGENAFSRE.SVTHERBHGNJNLGBUVQRGURSYNTNAQVJVYYPURPXONPXSBEGURCYNA
```

**Expected:** GSGCQBRFAGRAPELCGBHEGENSSVPFBJRZHFGQVFTHVFRBHESYNTGENAFSRE.SVTHERBHGNJNLGBUVQRGURSYNTNAQVJVYYPURPXONPXSBEGURCYNA TFTP DOESNT ENCRYPT OUR TRAFFIC SO WE MUST DISGUISE OUR FLAG TRANSFER. FIGURE OUT A WAY TO HIDE THE FLAG AND I WILL CHECK BACK FOR THE PLAN ... VHFRQGURCEBTENZNAQUVQVGJVGU-QHRQVYVTRAPR.PURPXBHGGURCUBGBF I USED THE PROGRAM AND HID IT WITH - DUEDILIGENCE. CHECK OUT THE PHOTOS

### 2. The files (command 2)

First the instructions!

```bash
cat plan
VHFRQGURCEBTENZNAQUVQVGJVGU-QHRQVYVTRAPR.PURPXBHGGURCUBGBF
```

**Expected:** GSGCQBRFAGRAPELCGBHEGENSSVPFBJRZHFGQVFTHVFRBHESYNTGENAFSRE.SVTHERBHGNJNLGBUVQRGURSYNTNAQVJVYYPURPXONPXSBEGURCYNA TFTP DOESNT ENCRYPT OUR TRAFFIC SO WE MUST DISGUISE OUR FLAG TRANSFER. FIGURE OUT A WAY TO HIDE THE FLAG AND I WILL CHECK BACK FOR THE PLAN ... VHFRQGURCEBTENZNAQUVQVGJVGU-QHRQVYVTRAPR.PURPXBHGGURCUBGBF I USED THE PROGRAM AND HID IT WITH - DUEDILIGENCE. CHECK OUT THE PHOTOS

### 3. The files (command 3)

First the instructions!

```bash
binwalk *.bmp

Scan Time:     2021-03-30 13:24:45
Target File:   /root/CTFs/Picoctf-2021/tftp/picture1.bmp
MD5 Checksum:  64ff3e09f841809a58841fb446299de0
Signatures:    391

DECIMAL       HEXADECIMAL     DESCRIPTION
--------------------------------------------------------------------------------
0             0x0             PC bitmap, Windows 3.x format,, 605 x 454 x 24

Scan Time:     2021-03-30 13:24:46
Target File:   /root/CTFs/Picoctf-2021/tftp/picture2.bmp
MD5 Checksum:  6a38935acc75a8042dee58d7641f437b
Signatures:    391

DECIMAL       HEXADECIMAL     DESCRIPTION
--------------------------------------------------------------------------------
0             0x0             PC bitmap, Windows 3.x format,, 4032 x 3024 x 24
2815484       0x2AF5FC        Broadcom header, number of sections: 793596227,
5539633       0x548731        rzip compressed data - version 87.76 (1415270489 bytes)
6120249       0x5D6339        LANCOM OEM file
8201345       0x7D2481        LANCOM firmware header, model: "QXKRYLQXKQXKQWKOUJNTIKQFIODIODJPELRGMSHMSHMSHLRGJPEHNCIODNTIRXMRXMZbWgqejuinznkwkiuiqxmlmcOPFCD:@@6?>4@?5A>5B?6A>5?;2>;2>;2>;", firmware version: "JPWJ", RC74, build 87 ("OVIPWJQX")
8249741       0x7DE18D        LANCOM firmware header, model: "OVJPXMPXMPXMPXMPXMOWLOWLPXMOWLOWLOWLPXMOWLOWLQYNT\Q[eY]j^arefwjbsf`maWaU=D9/3(8:0:;1AB8=>4>>4=;2=:1=:1=:1>;2?39:0;:0=5@=4?;2=:1>;2?UPATO@TO@UPATO@TO@TO@UPAVQBUPAUPAUPAVQBUPATPARO@SPA
13654843      0xD05B3B        HPACK archive data
13840991      0xD3325F        StuffIt Deluxe Segment (data): fVgiYfiYcfVbeUadT_bR\_O\_O_bRadT`cS^aQ\_OZ]M]_O`aQ_`P_`P^_O^^N^^N^^N__O``P`^OebSb_Pc`Qb`Q__O^_O`aQbcScdTcdT^_O[\LUVFTUEWWGXYIWZJ
14459717      0xDCA345        StuffIt Deluxe Segment (data): fV`aQYZJTUEWXHYZJUUESSCWWGYWHZWH\YJa^OeaRa\MUO@[TE]TF[RDXOAaXJ[RDRI;SJUL>UL>VM?XOAXOAWN@TK>SJ=UL?WNAUL?RIVM@WNATK>RILE6NE7UL>UL>VM?YPBWN@VM?VM?WN@WN@VM?RI;PG9QH:
```

**Expected:** GSGCQBRFAGRAPELCGBHEGENSSVPFBJRZHFGQVFTHVFRBHESYNTGENAFSRE.SVTHERBHGNJNLGBUVQRGURSYNTNAQVJVYYPURPXONPXSBEGURCYNA TFTP DOESNT ENCRYPT OUR TRAFFIC SO WE MUST DISGUISE OUR FLAG TRANSFER. FIGURE OUT A WAY TO HIDE THE FLAG AND I WILL CHECK BACK FOR THE PLAN ... VHFRQGURCEBTENZNAQUVQVGJVGU-QHRQVYVTRAPR.PURPXBHGGURCUBGBF I USED THE PROGRAM AND HID IT WITH - DUEDILIGENCE. CHECK OUT THE PHOTOS

### 4. Steghide

Time to get the flag:

```bash
steghide extract -sf picture2.bmp
Enter passphrase:
steghide: could not extract any data with that passphrase!
```

**Expected:** VHFRQGURCEBTENZNAQUVQVGJVGU-QHRQVYVTRAPR.PURPXBHGGURCUBGBF I USED THE PROGRAM AND HID IT WITH - DUEDILIGENCE. CHECK OUT THE PHOTOS

### 5. Steghide (command 2)

Time to get the flag:

```bash
steghide extract -sf picture3.bmp
Enter passphrase: DUEDILIGENCE
wrote extracted data to "flag.txt".
```

**Expected:** VHFRQGURCEBTENZNAQUVQVGJVGU-QHRQVYVTRAPR.PURPXBHGGURCUBGBF I USED THE PROGRAM AND HID IT WITH - DUEDILIGENCE. CHECK OUT THE PHOTOS

### 6. Steghide (command 3)

Time to get the flag: Documented artifact: <REDACTED_FLAG>

**Expected:** VHFRQGURCEBTENZNAQUVQVGJVGU-QHRQVYVTRAPR.PURPXBHGGURCUBGBF I USED THE PROGRAM AND HID IT WITH - DUEDILIGENCE. CHECK OUT THE PHOTOS

## Placeholders to review

`GSGCQBRFAGRAPELCGBHEGENSSVPFBJRZHFGQVFTHVFRBHESYNTGENAFSRE`, `SVTHERBHGNJNLGBUVQRGURSYNTNAQVJVYYPURPXONPXSBEGURCYNA`, `VHFRQGURCEBTENZNAQUVQVGJVGU`, `QHRQVYVTRAPR`, `PURPXBHGGURCUBGBF`, `DECIMAL`, `HEXADECIMAL`, `DESCRIPTION`, `LANCOM`, `OEM`, `JPWJ`, `RC74`, `OVIPWJQX`, `OVJPXMPXMPXMPXMPXMOWLOWLPXMOWLOWLOWLPXMOWLOWLQYNT`, `UPATO`, `UPAVQBUPAUPAUPAVQBUPATPARO`, `SPA`, `HPACK`, `N__O`, `Q__O`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
