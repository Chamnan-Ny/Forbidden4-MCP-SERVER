# Начальный анализ

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-44714C56CFAA0DCB`
> Repository: acisoru/ctfcup2025-quals
> Original path: tasks/forensic/BimboIncident/solve/README.md
> Source: https://github.com/acisoru/ctfcup2025-quals/blob/299f6cbd94b6f094eb4c8323d306c7478fdb799a/tasks/forensic/BimboIncident/solve/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `memory_forensics`
**Platform:** Ctfcup 2025 Quals
**Difficulty:** 

## Description

Public ctfcup 2025 quals write-up for Начальный анализ.

## Concept

Public ctfcup 2025 quals write-up for Начальный анализ.

## Objective

Reproduce the documented solution for Начальный анализ and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, file, volatility, ida

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** Send 1 BTC to ZmFrZV9hZGRyZXNfanVzdF9zb2x2ZV90aGVfdGFzaw to get back your Birking bag!
Your encryption id: WJA^LEJEIEHREVARE

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
PID     PPID    ImageFileName   Offset(V)       Threads Handles SessionId       Wow64   CreateTime      ExitTime        File output
4       0       System  0xcd04fa086040  135     -       N/A     False   2025-10-03 06:45:47.000000 UTC  N/A     Disabled
92      4       Registry        0xcd04fa0d5080  4       -       N/A     False   2025-10-03 06:45:36.000000 UTC  N/A     Disabled
304     4       smss.exe        0xcd04faf53040  4       -       N/A     False   2025-10-03 06:45:47.000000 UTC  N/A     Disabled
416     404     csrss.exe       0xcd04fb998140  12      -       0       False   2025-10-03 06:45:49.000000 UTC  N/A     Disabled
488     404     wininit.exe     0xcd04fe1960c0  5       -       0       False   2025-10-03 06:45:49.000000 UTC  N/A     Disabled
496     480     csrss.exe       0xcd04fe221140  13      -       1       False   2025-10-03 06:45:49.000000 UTC  N/A     Disabled
576     480     winlogon.exe    0xcd04fe288080  7       -       1       False   2025-10-03 06:45:49.000000 UTC  N/A     Disabled
632     488     services.exe    0xcd04fe2c4080  9       -       0       False   2025-10-03 06:45:49.000000 UTC  N/A     Disabled
648     488     lsass.exe       0xcd04fe2f50

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
Offset  Base    Size    Name    Path    File output
0xcd04fa054010  0xf80508e0a000  0x1046000       ntoskrnl.exe    \SystemRoot\system32\ntoskrnl.exe       Disabled
0xcd04fa053c50  0xf80508910000  0x6000  hal.dll \SystemRoot\system32\hal.dll    Disabled
0xcd04fa053de0  0xf80508980000  0x49000 kdcom.dll       \SystemRoot\system32\kdnet.dll  Disabled
0xcd04fa054420  0xf80508920000  0x5c000 kdstub.dll      \SystemRoot\system32\kd_02_8086.dll     Disabled
0xcd04fa0545e0  0xf805088e0000  0x28000 mcupdate.dll    \SystemRoot\system32\mcupdate_AuthenticAMD.dll  Disabled
0xcd04fa054790  0xf80508a00000  0x6a000 CLFS.SYS        \SystemRoot\System32\drivers\CLFS.SYS   Disabled
0xcd04fa054940  0xf805089d0000  0x27000 tm.sys  \SystemRoot\System32\drivers\tm.sys     Disabled
0xcd04fa054af0  0xf80508a70000  0x1a000 PSHED.dll       \SystemRoot\system32\PSHED.dll  Disabled
0xcd04fa054cb0  0xf80508a90000  0xb000  BOOTVID.dll     \SystemRoot\system32\BOOTVID.dll        Disabled
0xcd04fa055010  0xf80508bc0000  0x6f000 FLTMGR.SYS      \SystemRoot\System32\drivers\FLTMGR.SYS Disabled
0xcd04fa0551d0  0xf80508c60000  0x62000 msrpc.sys       \SystemRoot\System32\drivers\msrpc.sys  Disabled
0xcd04fa055390  0

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

**Expected:** windows.files # для отображения всех файлов
windows.dump --virtaddr 0xcd0500cdddc0 # для дампа

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

Documented artifact:
4440    1208            0x615ab340      12      -       1       False   2025-10-03 06:47:27.000000 UTC  N/A     Disabled
109326067179852 16842752        �0�h��  0x61cf4dc6      1135607808      -       N/A     True    2015-06-12 00:33:53.000000 UTC  -       Disabled
82751134957568  0       ��C���  0x61cf4e46      3664773120      -       N/A     True    2015-06-11 22:16:27.000000 UTC  -       Disabled
0       0               0x639ac59e      2570059776      -       -       True    2015-06-11 19:12:47.000000 UTC  -       Disabled
17611513397252  455266533352            0x7ffa18919aa8  6553646 -       -       True    2025-09-30 15:59:14.000000 UTC  -       Disabled
2236    632     NisSrv.exe      0x7ffa20081300  5       -       0       False   2025-10-03 06:45:52.000000 UTC  N/A     Disabled
...
4440    1208            0xcd0501a08340  12      -       1       False   2025-10-03 06:47:27.000000 UTC  N/A     Disabled

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

**Expected:** windows.memmap --pid 4 --dump

## Source

- Repository: `acisoru/ctfcup2025-quals`
- Path: `tasks/forensic/BimboIncident/solve/README.md`
- Commit: `299f6cbd94b6f094eb4c8323d306c7478fdb799a`
- URL: https://github.com/acisoru/ctfcup2025-quals/blob/299f6cbd94b6f094eb4c8323d306c7478fdb799a/tasks/forensic/BimboIncident/solve/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
