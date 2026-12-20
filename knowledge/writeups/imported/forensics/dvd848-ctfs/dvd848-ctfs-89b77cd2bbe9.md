# Satellite

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3221D9CA359FFFBE`
> Repository: Dvd848/CTFs
> Original path: 2019_GoogleCTF_BQ/Satellite.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2019_GoogleCTF_BQ/Satellite.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** 2019 GoogleCTF BQ
**Difficulty:** 

## Description

Placing your ship in range of the Osmiums, you begin to receive signals. Hoping that you are not detected, because it's too late now, you figure that it may be worth finding out what these signals mean and what information might be "borrowed" from them. Can you hear me Captain Tim? Floating in your tin can there? Your tin can has a wire to ground control? Find something to do that isn't staring at the Blue Planet. A binary file was attached.

## Concept

Placing your ship in range of the Osmiums, you begin to receive signals. Hoping that you are not detected, because it's too late now, you figure that it may be worth finding out what these signals mean and what information might be "borrowed" from them. Can you hear me Captain Tim? Floating in your tin can there? Your tin can has a wire to ground control? Find something to do that isn't staring at the Blue Planet. A binary file was attached.

## Objective

Reproduce the documented solution for Satellite and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

strings, file, tshark, ghidra

## Phases

### exploitation: Solution

Let's run the attached binary: Since we don't know what the program is expecting, let's check the binary with Ghidra (according to the strings this is a Golang binary, so we first run golang_renamer.py on it): It looks like the satellite name should be "osmium", let's try that: The password is redacted! First, let's peek at the Google Docs file.It contains a single line, base64 encoded: Let's decode it: Obviously, the password must have been sent over the network, let's try to sniff it. We got t

Documented artifact:
Hello Operator. Ready to connect to a satellite?
Enter the name of the satellite to connect to or 'exit' to quit
test
Unrecognized satellite: test

### exploitation: Solution (command 2)

Let's run the attached binary: Since we don't know what the program is expecting, let's check the binary with Ghidra (according to the strings this is a Golang binary, so we first run golang_renamer.py on it): It looks like the satellite name should be "osmium", let's try that: The password is redacted! First, let's peek at the Google Docs file.It contains a single line, base64 encoded: Let's decode it: Obviously, the password must have been sent over the network, let's try to sniff it. We got t

Documented artifact:
004f8b95 e8 e6 12        CALL       strings.ToLower                                                                undefined strings.ToLower(long *
                 fe ff
        004f8b9a 48 8b 44        MOV        RAX,qword ptr [RSP + local_160]
                 24 10
        004f8b9f 48 8b 4c        MOV        param_4,qword ptr [RSP + local_158]
                 24 18
        004f8ba4 48 83 f9 05     CMP        param_4,0x5
        004f8ba8 75 12           JNZ        LAB_004f8bbc
        004f8baa 81 38 65        CMP        dword ptr [RAX],"exit"
                 78 69 74
        004f8bb0 75 0a           JNZ        LAB_004f8bbc
        004f8bb2 80 78 04 0a     CMP        byte ptr [RAX + 0x4]=>DAT_00000004+1,0xa                                       = null
        004f8bb6 0f 84 ea        JZ         LAB_004f8ca6
                 00 00 00
                             LAB_004f8bbc                                    XREF[2]:     004f8ba8(j), 004f8bb0(j)  
        004

### exploitation: Solution (command 3)

Let's run the attached binary: Since we don't know what the program is expecting, let's check the binary with Ghidra (according to the strings this is a Golang binary, so we first run golang_renamer.py on it): It looks like the satellite name should be "osmium", let's try that: The password is redacted! First, let's peek at the Google Docs file.It contains a single line, base64 encoded: Let's decode it: Obviously, the password must have been sent over the network, let's try to sniff it. We got t

```bash
Enter the name of the satellite to connect to or 'exit' to quit
osmium
Establishing secure connection to osmium
 satellite...
Welcome. Enter (a) to display config data, (b) to erase all data or (c) to disconnect
a
Username: brewtoot password: <REDACTED_SECRET>       166.00 IS-19 2019/05/09 00:00:00        Swath 640km     Revisit capacity twice daily, anywhere Resolution panchromatic: 30cm multispectral: 1.2m        Daily acquisition capacity: 220,000km²  Remaining config data written to: https://docs.google.com/document/d/14eYPluD_pi3824GAFanS29tWdTcKxP_XUxx7e303-3E
```

## Source

- Repository: `Dvd848/CTFs`
- Path: `2019_GoogleCTF_BQ/Satellite.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2019_GoogleCTF_BQ/Satellite.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
