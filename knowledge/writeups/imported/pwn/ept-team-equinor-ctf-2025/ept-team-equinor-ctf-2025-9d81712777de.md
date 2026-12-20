# Fiftiweb: FortiWeb CVE-2025-52970 auth bypass

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7A5D9854C622D9A8`
> Repository: ept-team/equinor-ctf-2025
> Original path: writeups/pwn/Fiftiweb/coldboots/README.md
> Source: https://github.com/ept-team/equinor-ctf-2025/blob/98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d/writeups/pwn/Fiftiweb/coldboots/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `format_string`
**Platform:** Equinor CTF 2025
**Difficulty:** 

## Description

When I solved this, I did not realize I could leak IV. So I rearranged my cookie to solve without IV. Cookie from remote is user=user&exp=199917206\nrole=admin but since cu_protected_handler only checks for user= and role= as a string, it doesn't matter where in the cookie these are. Exp isn't used, so i just swapped them. My payload is exp=199917206&user=user\nrole=admin. It was after I solved it that I realized that IV leaks into the content-type of era=2, where the challenge author has deliberately padded out the content-type of accepted_content_types[2] to 24bytes so it will keep reading the IV until it hits that NULL byte.

## Concept

Opened mod_fifti.so in Ghidra. It's nice that the challenge author created a short and consie file with debug symbols, lucky us! I started by looking for Era Payload and AuthHash. I found one for a format string and one for sscanf.

## Objective

Reproduce the documented solution for Fiftiweb: FortiWeb CVE-2025-52970 auth bypass and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

curl, python, gdb, file, ghidra, docker, pycryptodome

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** Team: coldboots (https://ctftime.org/team/144114/)
Author: @ciphr
Date: 11.11.2025

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
001044e4	s_Era=%d&Payload=%s&AuthHash=%s_001044d2	ds "Era=%d&Payload=%s&AuthHash=%s"
0010404a	s_Era=%%1d&Payload=%%%d[^&]&AuthHa_00104030	ds "Era=%%1d&Payload=%%%d[^&]&AuthHash=%%%ds"

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
tVar10 = time((time_t *)0x0);
pcVar17 = (char *)apr_psprintf(*param_1,"user=%s&exp=%ld\nrole=%s",local_590,tVar10 + 0xe10,ppcVar19[2]);
lVar14 = apr_psprintf(uVar8,"Era=%d&Payload=%s&AuthHash=%s",0,out,puVar12);

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

Documented artifact:
__snprintf_chk(input_string,0x80,1,0x80,"Era=%%1d&Payload=%%%d[^&]&AuthHash=%%%ds",0x1000,0x40);
iVar1 = __isoc99_sscanf(INPUT_STIRNG,input_string,&EraIdx,Payload,AuthHash);
key = (uchar *)(nCfg_debug_zone_ptr + 0x58 + (long)EraIdx * 0x20);
iv = (uchar *)(nCfg_debug_zone_ptr + 0x48);

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

Documented artifact:
RUN echo "set auto-load safe-path /" >> /root/.gdbinit
RUN curl -qsL 'https://install.pwndbg.re' | sh -s -- -t pwndbg-gdb

CMD ["apache2ctl", "-D", "FOREGROUND", "-X"]

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

**Expected:** fiftiKeyHexEra0 4141414141414141414141414141414141414141414141414141414141414141
    fiftiKeyHexEra1 4242424242424242424242424242424242424242424242424242424242424242
    fiftiIVHex 4343434343434343

## Source

- Repository: `ept-team/equinor-ctf-2025`
- Path: `writeups/pwn/Fiftiweb/coldboots/README.md`
- Commit: `98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d`
- URL: https://github.com/ept-team/equinor-ctf-2025/blob/98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d/writeups/pwn/Fiftiweb/coldboots/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
