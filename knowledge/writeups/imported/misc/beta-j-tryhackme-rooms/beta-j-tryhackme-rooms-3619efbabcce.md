# Snort Challenge - Live Attacks

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-71ED900980DAD742`
> Repository: beta-j/TryHackMe-Rooms
> Original path: Snort Challenge - Live Attacks.md
> Source: https://github.com/beta-j/TryHackMe-Rooms/blob/707f177b673d11324a9bc8e60c237284d4c428b1/Snort%20Challenge%20-%20Live%20Attacks.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Description: Put your snort skills into practice and defend against a live attack Difficulty: Medium Link: https://tryhackme.com/room/snortchallenges2

## Concept

Description: Put your snort skills into practice and defend against a live attack Difficulty: Medium Link: https://tryhackme.com/room/snortchallenges2

## Objective

Reproduce the documented solution for Snort Challenge - Live Attacks and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Scenario 1 - BRUTE-FORCE
- Scenario 1 - BRUTE-FORCE (command 2)
- Scenario 2 - REVERSE-SHELL
- Scenario 2 - REVERSE-SHELL (command 2)

## Tools

file

## Phases

### exploitation: Scenario 1 - BRUTE-FORCE

[+] THE NARRATOR J&Y Enterprise is one of the top coffee retails in the world. They are known as tech-coffee shops and serve millions of coffee lover tech geeks and IT specialists every day. They are famous for specific coffee recipes for the IT community and unique names for these products. Their top five recipe names are; WannaWhite, ZeroSleep, MacDown, BerryKeep and CryptoY. J&Y's latest recipe, "Shot4J", attracted great attention at the global coffee festival. J&Y officials promised that the

```bash
=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+

WARNING: No preprocessors configured for policy 0.
03/30-15:37:49.833965 {target_ip}:46672 -> {target_ip}:22
TCP TTL:64 TOS:0x0 ID:11396 IpLen:20 DgmLen:136 DF
***AP*** Seq: 0xBC6FA7D3  Ack: 0xA63CE63D  Win: 0x1E1  TcpLen: 32
TCP Options (3) => NOP NOP TS: 1884581438 4119688867
0x0000: 02 6D 84 B4 B4 1B 02 67 7A 27 40 23 08 00 45 00  .m.....gz'@#..E.
0x0010: 00 88 2C 84 40 00 40 06 78 96 0A 0A F5 24 0A 0A  ..,.@.@.x....$..
0x0020: 8C 1D B6 50 00 16 BC 6F A7 D3 A6 3C E6 3D 80 18  ...P...o.....
0x0040: 76 A3 00 00 00 40 F5 0D B1 D3 B5 62 BB FB 8E CF  v....@.....b....
0x0050: E9 58 E8 C5 EE DA 8C BB 0A CA FE D9 DC 38 1D EF  .X...........8..
0x0060: 13 2B 5C EE 84 76 CC CA C0 39 B3 24 71 42 E5 B3  .+\..v...9.$qB..
0x0070: 1E 64 30 87 99 AD 76 AC 5B D8 CC 90 40 DC 0B 81  .d0...v.[...@...
0x0080: D1 29 AD FE 69 CB E3 36 B9 20 7C 14 8F 0F 30 1F  .)..i..6. |...0.
0x0090: 7A 3F 8F CB CB 30                                z?...0

=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+
```

**Expected:** ubuntu:~$ sudo snort -v -l .
...
ubuntu:~$ sudo snort -r snort.log.1743349069 -n 30
...
ubuntu:~$ sudo snort -r snort.log.1743349069 | grep :22
...
ubuntu:~$ sudo snort -r snort.log.1743349069 -X -n 50
...
ubuntu:~$ nano /etc/snort/rules/local.rules
...
ubuntu:~$ sudo snort -c /etc/snort/rules/local.rules -A console
...
ubuntu:~$ sudo snort -c /etc/snort/rules/local.rules -A full

### exploitation: Scenario 1 - BRUTE-FORCE (command 2)

[+] THE NARRATOR J&Y Enterprise is one of the top coffee retails in the world. They are known as tech-coffee shops and serve millions of coffee lover tech geeks and IT specialists every day. They are famous for specific coffee recipes for the IT community and unique names for these products. Their top five recipe names are; WannaWhite, ZeroSleep, MacDown, BerryKeep and CryptoY. J&Y's latest recipe, "Shot4J", attracted great attention at the global coffee festival. J&Y officials promised that the

Documented artifact:
alert tcp {target_ip} any -> any 22 (msg:"SSH attempt from malicious IP"; sid:1000001; rev:1;)

**Expected:** ubuntu:~$ sudo snort -v -l .
...
ubuntu:~$ sudo snort -r snort.log.1743349069 -n 30
...
ubuntu:~$ sudo snort -r snort.log.1743349069 | grep :22
...
ubuntu:~$ sudo snort -r snort.log.1743349069 -X -n 50
...
ubuntu:~$ nano /etc/snort/rules/local.rules
...
ubuntu:~$ sudo snort -c /etc/snort/rules/local.rules -A console
...
ubuntu:~$ sudo snort -c /etc/snort/rules/local.rules -A full

### exploitation: Scenario 2 - REVERSE-SHELL

[+] THE NARRATOR Good Job! Glad to have you in the team! [+] J.A.V.A. Congratulations sir. It is inspiring watching you work. [+] You Thanks team. J.A.V.A. can you do a quick scan for me? We haven't investigated the outbound traffic yet. [+] J.A.V.A. Yes, sir. Outbound traffic investigation has begun. [+] THE NARRATOR The outbound traffic? Why? [+] YOU We have stopped some inbound access attempts, so we didn't let the bad guys get in. How about the bad guys who are already inside? Also, no need

```bash
03/30-16:25:18.062345 {target_ip}:54148 -> {target_ip}:4444
TCP TTL:64 TOS:0x0 ID:3091 IpLen:20 DgmLen:54 DF
***AP*** Seq: 0x7E0E4D82  Ack: 0xB96AF664  Win: 0x1EB  TcpLen: 32
TCP Options (3) => NOP NOP TS: 2358744824 1980912523
=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+=+
```

**Expected:** ubuntu:~$ sudo snort -v -l .
...
ubuntu:~$ sudo snort -r snort.log.1743351878
...
ubuntu@ip-10-10-210-31:~$ sudo snort -r snort.log.1743351878 -d 'port 4444'
...
ubuntu:~$ sudo snort -c /etc/snort/rules/local.rules -A console
...
ubuntu:~$ sudo snort -c /etc/snort/rules/local.rules -A full

### exploitation: Scenario 2 - REVERSE-SHELL (command 2)

[+] THE NARRATOR Good Job! Glad to have you in the team! [+] J.A.V.A. Congratulations sir. It is inspiring watching you work. [+] You Thanks team. J.A.V.A. can you do a quick scan for me? We haven't investigated the outbound traffic yet. [+] J.A.V.A. Yes, sir. Outbound traffic investigation has begun. [+] THE NARRATOR The outbound traffic? Why? [+] YOU We have stopped some inbound access attempts, so we didn't let the bad guys get in. How about the bad guys who are already inside? Also, no need

Documented artifact:
alert tcp any 4444 <> any any (msg:"Possible reverse shell on port 4444"; sid:1000001; rev:1;)
alert tcp {target_ip} any <> any any (msg: "Malicious IP detected"; sid:1000002; rev:2;)

**Expected:** ubuntu:~$ sudo snort -v -l .
...
ubuntu:~$ sudo snort -r snort.log.1743351878
...
ubuntu@ip-10-10-210-31:~$ sudo snort -r snort.log.1743351878 -d 'port 4444'
...
ubuntu:~$ sudo snort -c /etc/snort/rules/local.rules -A console
...
ubuntu:~$ sudo snort -c /etc/snort/rules/local.rules -A full

## Source

- Repository: `beta-j/TryHackMe-Rooms`
- Path: `Snort Challenge - Live Attacks.md`
- Commit: `707f177b673d11324a9bc8e60c237284d4c428b1`
- URL: https://github.com/beta-j/TryHackMe-Rooms/blob/707f177b673d11324a9bc8e60c237284d4c428b1/Snort%20Challenge%20-%20Live%20Attacks.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
