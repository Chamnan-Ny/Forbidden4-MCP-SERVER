# Ophelia's Truth 3

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-38D5AF877DE2099F`
> Repository: Cryptonite-MIT/niteCTF-2025
> Original path: forensics/ophelias_truth_3/README.md
> Source: https://github.com/Cryptonite-MIT/niteCTF-2025/blob/4843a9002bdabb7897a5a3d6ec8e225999dabf55/forensics/ophelias_truth_3/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `malware_analysis`
**Platform:** NiteCTF 2025
**Difficulty:** 

## Description

Public nitectf 2025 write-up for Ophelia's Truth 3.

## Concept

Public nitectf 2025 write-up for Ophelia's Truth 3.

## Objective

Reproduce the documented solution for Ophelia's Truth 3 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, file, volatility

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
find './AppData/Local/Temp' -maxdepth 1 -name "wct*.tmp" -size 8c
./AppData/Local/Temp/wctCCD7.tmp

xxd './AppData/Local/Temp/wctCCD7.tmp'
00000000: 6b73 7970 756e 6e0b                      ksypunn.
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
python vol.py -f ophelia.raw windows.filescan.FileScan | grep thumbcache

0xc201a3dc8910.0\Users\Igor\AppData\Local\Microsoft\Windows\Explorer\thumbcache_777.db
0xc201a485c900  \Windows\System32\thumbcache.dll
0xc201a485dd50  \Users\Igor\AppData\Local\Microsoft\Windows\Explorer\thumbcache_16.db
0xc201a485ecf0  \Users\Igor\AppData\Local\Microsoft\Windows\Explorer\thumbcache_idx.db
0xc201a4868480  \Users\Igor\AppData\Local\Microsoft\Windows\Explorer\thumbcache_48.db
0xc201a486c490  \Users\Igor\AppData\Local\Microsoft\Windows\Explorer\thumbcache_256.db
0xc201a4b7ec60  \Users\Igor\AppData\Local\Microsoft\Windows\Explorer\thumbcache_32.db
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
xxd ophelia.raw | grep -E '8588 5bac 9ff4 755d' -A 10 -B 1

1b78ca850: 0000 0000 0000 0000 0000 0000 46b5 b743  ............F..C
1b78ca860: c23d 31ea 8588 5bac 9ff4 755d 85c8 477c  .=1...[...u]..G|
1b78ca870: 48fc 856f 905f d1a5 576b 6ad2 d243 9825  H..o._..Wkj..C.%
1b78ca880: e5a9 de74 d3bb 0dcd 3bb1 a3bb 5b05 4acd  ...t....;...[.J.
1b78ca890: 5875 b3cc c036 bc41 ec10 9eef f838 748d  Xu...6.A.....8t.
1b78ca8a0: 2ab0 4116 1d61 0b3a fcd5 730a 1d61 0b3a  *.A..a.:..s..a.:
1b78ca8b0: fcd5 730a 3ee3 1249 6184 0ce5 f6d4 689b  ..s.>..Ia.....h.
1b78ca8c0: 7e50 38cb b7d9 651d febb fd43 47d7 392a  ~P8...e....CG.9*
1b78ca8d0: f53f d7ea 1d61 0b3a fcd5 730a 74d7 3f5e  .?...a.:..s.t.?^
1b78ca8e0: 5ec4 331d 2757 08a7 33a6 26f0 90b0 b9fb  ^.3.'W..3.&.....
1b78ca8f0: f010 a012 1d61 0b3a fcd5 730a 65dd 0768  .....a.:..s.e..h
1b78ca900: 3ced 1f7a cb8f 16b2 8587 0408 f838 748d  <..z.........8t.

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

**Expected:** 1b78ca860: 46b5 b743 c23d 31ea 8588 5bac 9ff4 755d
                               └──────────────────┘
                               Encrypted "AVI LIST"

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

Documented artifact:
00000000: 5249 4646 0461 0700 4156 4920 4c49 5354  RIFF.a..AVI LIST
00000010: 3812 0000 6864 726c 6176 6968 3800 0000  8...hdrlavih8...
00000020: 3582 0000 a861 0000 0000 0000 1009 0000  5....a..........
00000030: 8000 0000 0000 0000 0100 0000 0000 1000  ................
00000040: 0005 0000 d002 0000 0000 0000 0000 0000  ................
00000050: 0000 0000 0000 0000 4c49 5354 e010 0000  ........LIST....
00000060: 7374 726c 7374 7268 3800 0000 7669 6473  strlstrh8...vids
00000070: 464d 5034 0000 0000 0000 0000 0000 0000  FMP4............
00000080: 0100 0000 1e00 0000 0000 0000 8000 0000  ................
00000090: ddb8 0000 ffff ffff 0000 0000 0000 0000  ................
000000a0: 0005 d002 7374 7266 2800 0000 2800 0000  ....strf(...(...
000000b0: 0005 0000 d002 0000 0100 1800 464d 5034  ............FMP4
000000c0: 0030 2a00 0000 0000 0000 0000 0000 0000  .0*.............
000000d0: 0000 0000 4a55 4e4b 1810 0000 0400 0000  ....JUNK........
000000e0: 0000 0000 3030 6463 0000 0000 0000 0000  ....00dc........

## Source

- Repository: `Cryptonite-MIT/niteCTF-2025`
- Path: `forensics/ophelias_truth_3/README.md`
- Commit: `4843a9002bdabb7897a5a3d6ec8e225999dabf55`
- URL: https://github.com/Cryptonite-MIT/niteCTF-2025/blob/4843a9002bdabb7897a5a3d6ec8e225999dabf55/forensics/ophelias_truth_3/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
