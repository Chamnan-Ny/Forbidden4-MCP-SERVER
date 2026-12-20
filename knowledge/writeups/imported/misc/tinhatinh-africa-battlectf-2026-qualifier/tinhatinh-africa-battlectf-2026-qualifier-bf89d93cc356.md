# VULN#003 — c-ares CAA parser reads two bytes past a zero-length RDATA

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DBA06BE0E4E0A7E4`
> Repository: tinhatinh/Africa-battleCTF-2026-Qualifier
> Original path: VULN003.md
> Source: https://github.com/tinhatinh/Africa-battleCTF-2026-Qualifier/blob/aaf323c4d1b8c20fee00776090db5c59ca3c59aa/VULN003.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Africa BattleCTF 2026 Qualifier
**Difficulty:** 

## Description

VULN#003 — 40 points. A DNS response inspection service parses whatever DNS reply you send it. You are given the exact source tree the target binary is built from. The handout is a c-ares-src.tar.gz archive of the c-ares resolver library. The remote service listens on TCP and takes a 4-byte big-endian length followed by that many raw bytes, which it parses as a DNS response. It answers with a single status line — bad length, not valid, no effect, insufficient or confirmed — and only the intended memory-safety finding returns the flag.

## Concept

VULN#003 — 40 points. A DNS response inspection service parses whatever DNS reply you send it. You are given the exact source tree the target binary is built from. The handout is a c-ares-src.tar.gz archive of the c-ares resolver library. The remote service listens on TCP and takes a 4-byte big-endian length followed by that many raw bytes, which it parses as a DNS response. It answers with a single status line — bad length, not valid, no effect, insufficient or confirmed — and only the intended memory-safety finding returns the flag.

## Objective

Reproduce the documented solution for VULN#003 — c-ares CAA parser reads two bytes past a zero-length RDATA and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Service protocol
- Locating the exact revision
- The bug
- The bug (command 2)

## Tools

python, file, git

## Phases

### analysis: Service protocol

The framing was established by probing: So the prefix is 4-byte big-endian, not the 2-byte DNS/TCP prefix. The size limit sits between the largest accepted probe (8097 bytes) and the first rejected one (8261 bytes). The service is also rate limited — roughly one request per minute — so every probe series was paced with a ~68 s gap and retried on rate limited. The verdicts themselves turned out to be an application-level classification, not a raw c-ares return code. A fingerprint table of 14 pars

**Expected:** text           -> b'status: bad length\n'
http           -> b'status: bad length\n'
2byte-A 44     -> b'status: bad length\n'
4byte-A 44     -> b'status: no effect\n'
R_8192 sent=8261 -> status: bad length

### analysis: Locating the exact revision

Every file in the tarball was hashed as a git blob and matched against an upstream c-ares clone. At commit 89e9eeb4 87 of 89 files are byte-identical; the only mismatches are CMakeLists.txt and Makefile.am, which differ because of duplicate basenames in the build. That pins the tree to: The supplied tree sits two days after CAA parsing was added and two days before its first security fix.

**Expected:** 4d6975b3 2020-09-28 19:39:03 -0400 Fix OSSFuzz reported issue in CAA reply parsing
89e9eeb4 2020-09-26 11:05:22 -0400 fuzz CAA parsing (#363)
f5b4c085 2020-09-26 07:47:06 -0400 Allow parsing of CAA Resource Record (#360)

### analysis: The bug

src/lib/ares_parse_caa_reply.c reads the CAA critical flag and the tag length before it has checked that the RDATA is at least two bytes long: The RR bounds check earlier in the loop only rejects RDATA that extends past the end of the message: With rr_len == 0 and the record placed at the very end of the message, aptr == abuf + alen, so the check passes. Lines 139 and 140 then dereference strptr[0] and strptr[1] (with strptr == aptr), both of which are outside the message buffer. The plength san

```c
/* Check if we are really looking at a CAA record */
      if ((rr_class == C_IN || rr_class == C_CHAOS) && rr_type == T_CAA)
        {
          strptr = aptr;
          ...
          caa_curr->critical = (int)*strptr++;  
          caa_curr->plength = (int)*strptr++;
          if (caa_curr->plength plength >= rr_len - 2)
            {
              status = ARES_EBADRESP;
              break;
            }
```

### analysis: The bug (command 2)

src/lib/ares_parse_caa_reply.c reads the CAA critical flag and the tag length before it has checked that the RDATA is at least two bytes long: The RR bounds check earlier in the loop only rejects RDATA that extends past the end of the message: With rr_len == 0 and the record placed at the very end of the message, aptr == abuf + alen, so the check passes. Lines 139 and 140 then dereference strptr[0] and strptr[1] (with strptr == aptr), both of which are outside the message buffer. The plength san

```c
rr_len = DNS_RR_LEN (aptr);
      aptr += RRFIXEDSZ;
      if (aptr + rr_len > abuf + alen)
        {
          status = ARES_EBADRESP;
          break;
        }
```

### analysis: The fix

Commit 4d6975b3ec24aba44331d235bbcabf899be56cf2 adds the missing length guard: The commit message cites OSS-Fuzz issue 26012, reported by David Drysdale, as a *use-of-uninitialized-value*. Built with ASan, the same read shows up as a heap-buffer-overflow.

Documented artifact:
caa_last = caa_curr;
-
-          caa_curr->critical = (int)*strptr++;  
+          if (rr_len critical = (int)*strptr++;
           caa_curr->plength = (int)*strptr++;
           if (caa_curr->plength plength >= rr_len - 2)

**Expected:** shows up as a heap-buffer-overflow.

### analysis: Reproducing locally

A harness was written that copies the input into an exact-size heap buffer (malloc(n)) and calls every c-ares reply parser on it, then built against a static libcares.a configured with fsanitize=address,undefined -fno-omit-frame-pointer -g -O1 in a gcc:13 container. Shape-directed fuzzing (several rounds of 300k–500k generated messages, including tiny rdlength values and pointers into RDATA) produced:

**Expected:** ==2996==ERROR: AddressSanitizer: heap-buffer-overflow on address 0x60400001dbf9
READ of size 1 at 0x60400001dbf9 thread T0
    #0 0x41abd6 in ares_parse_caa_reply /work/src/lib/ares_parse_caa_reply.c:139
    #1 0x4050d9 in run_parsers /work/harness/fuzz_harness.c:105
    #2 0x40af75 in main /work/harness/fuzz_harness.c:386

0x60400001dbf9 is located 0 bytes after 41-byte region [0x60400001dbd0,0x60400001dbf9)
allocated by thread T0 here:
    #0 0x770980c303ef in malloc (/usr/local/lib64/libasan.so.8+0xdb3ef)
    #1 0x40aeaa in main /work/harness/fuzz_harness.c:382

SUMMARY: AddressSanitizer: heap-buffer-overflow /work/src/lib/ares_parse_caa_reply.c:139 in ares_parse_caa_reply

### analysis: 1. Build the minimal trigger

The 41-byte message is a normal example.com/CAA response with a single CAA answer whose rdlength is zero and which ends exactly at the end of the buffer: The whole record is exactly 41 bytes, so the zero-length RDATA sits at abuf + alen and both *strptr++ reads fall outside the allocation.

**Expected:** abcd81800001000100000000076578616d706c6503636f6d0001010001c00c010100010000012c0000

### analysis: Result

Probe log line from the paced series: Independent re-send of the same 41-byte message:

**Expected:** Z1_caa_rdlen0            len=41    -> status: confirmed\x0aFLAG: <REDACTED_FLAG>\x0a [62B]
Z2_caa_rdlen1            len=42    -> status: insufficient\x0a [21B]
...
payload hex: abcd81800001000100000000076578616d706c6503636f6d0001010001c00c010100010000012c0000
attempt 0 -> b'status: confirmed\nFLAG: <REDACTED_FLAG>\n'

## Source

- Repository: `tinhatinh/Africa-battleCTF-2026-Qualifier`
- Path: `VULN003.md`
- Commit: `aaf323c4d1b8c20fee00776090db5c59ca3c59aa`
- URL: https://github.com/tinhatinh/Africa-battleCTF-2026-Qualifier/blob/aaf323c4d1b8c20fee00776090db5c59ca3c59aa/VULN003.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
