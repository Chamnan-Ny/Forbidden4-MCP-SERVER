# Zipper, Misc, 50pts

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C3BCE3B415D581DA`
> Repository: bl4de/ctf
> Original path: 2017/PlaidCTF_2017/zipper/zipper.md
> Source: https://github.com/bl4de/ctf/blob/7e48b1a697a898ac7a1e6856a91041afa529a8be/2017/PlaidCTF_2017/zipper/zipper.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2017
**Difficulty:** 

## Description

Something doesn't seem quite right with this zip [zipper.zip] file. Can you fix it and get the flag?

## Concept

Something doesn't seem quite right with this zip [zipper.zip] file. Can you fix it and get the flag?

## Objective

Reproduce the documented solution for Zipper, Misc, 50pts and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)

## Tools

file

## Phases

### exploitation: Solution

More detailed view shows the problem - filename has wrong size and no CENTRAL HEADER is present: If we try to unzip archive, we get an error: There's definitely problem with filename: Filename length (in bytes) shows that it should be 9001 bytes length, which is insane. Let's try to cut this off into reasonable 8 bytes: Now, it's getting much better: We get CENTRAL HEADER back, now we have to fix its Filename Length field as well. As we can see, the filename itself is blank, so we fill it using

Documented artifact:
bl4de:~/hacking/ctf/2017/PlaidCTF_2017/zipper $ zipinfo zipper.zip
Archive:  zipper.zip
Zip file size: 236 bytes, number of entries: 1
-rw-rw-r--  3.0 unx      246 tx defX 17-Apr-19 03:15 PlaidCTF
1 file, 246 bytes uncompressed, 70 bytes compressed:  71.5%

**Expected:** bl4de:~/hacking/ctf/2017/PlaidCTF_2017/zipper $ zipinfo zipper.zip
Archive:  zipper.zip
Zip file size: 236 bytes, number of entries: 1
warning:  filename too long--truncating.
[  ]
-rw-rw-r--  3.0 unx      246 tx defX 17-Apr-18 19:15
...
bl4de:~/hacking/ctf/2017/PlaidCTF_2017/zipper $ zipdetails -v zipper.zip

0000 0004 50 4B 03 04 LOCAL HEADER #1       04034B50
0004 0001 14          Extract Zip Spec      14 '2.0'
0005 0001 00          Extract OS            00 'MS-DOS'
0006 0002 02 00       General Purpose Flag  0002
                      [Bits 1-2]            2 'Fast Compression'
0008 0002 08 00       Compression Method    0008 'Deflated'
000A 0004 FC 99 92 4A Last Mod Time         4A9299FC 'Tue Apr 18 19:15:56 2017'
000E 0004 3E A9 2E 53 CRC                   532EA93E
0012 0004 46 00 00 00 Compressed Length     00000046
0016 0004 F6 00 00 00 Uncompressed Length   000000F6
001A 0002 29 23       Filename Length       2329
001C 0002 1C 00       Extra Length          001C
Truncated file (got 206, wanted 9001):
...
bl4de:~/hacking/ctf/2017/PlaidCTF_2017/zipper $ unzip zipper.zip
Archive:  zipper.zip
warning:  filename too long--truncating.
[  ]
:  bad extra field length (central)
...

### exploitation: Solution (command 2)

More detailed view shows the problem - filename has wrong size and no CENTRAL HEADER is present: If we try to unzip archive, we get an error: There's definitely problem with filename: Filename length (in bytes) shows that it should be 9001 bytes length, which is insane. Let's try to cut this off into reasonable 8 bytes: Now, it's getting much better: We get CENTRAL HEADER back, now we have to fix its Filename Length field as well. As we can see, the filename itself is blank, so we fill it using

Documented artifact:
bl4de:~/hacking/ctf/2017/PlaidCTF_2017/zipper $ cat PlaidCTF

Huzzah, you have captured the flag:
<REDACTED_FLAG>

**Expected:** bl4de:~/hacking/ctf/2017/PlaidCTF_2017/zipper $ zipinfo zipper.zip
Archive:  zipper.zip
Zip file size: 236 bytes, number of entries: 1
warning:  filename too long--truncating.
[  ]
-rw-rw-r--  3.0 unx      246 tx defX 17-Apr-18 19:15
...
bl4de:~/hacking/ctf/2017/PlaidCTF_2017/zipper $ zipdetails -v zipper.zip

0000 0004 50 4B 03 04 LOCAL HEADER #1       04034B50
0004 0001 14          Extract Zip Spec      14 '2.0'
0005 0001 00          Extract OS            00 'MS-DOS'
0006 0002 02 00       General Purpose Flag  0002
                      [Bits 1-2]            2 'Fast Compression'
0008 0002 08 00       Compression Method    0008 'Deflated'
000A 0004 FC 99 92 4A Last Mod Time         4A9299FC 'Tue Apr 18 19:15:56 2017'
000E 0004 3E A9 2E 53 CRC                   532EA93E
0012 0004 46 00 00 00 Compressed Length     00000046
0016 0004 F6 00 00 00 Uncompressed Length   000000F6
001A 0002 29 23       Filename Length       2329
001C 0002 1C 00       Extra Length          001C
Truncated file (got 206, wanted 9001):
...
bl4de:~/hacking/ctf/2017/PlaidCTF_2017/zipper $ unzip zipper.zip
Archive:  zipper.zip
warning:  filename too long--truncating.
[  ]
:  bad extra field length (central)
...

## Source

- Repository: `bl4de/ctf`
- Path: `2017/PlaidCTF_2017/zipper/zipper.md`
- Commit: `7e48b1a697a898ac7a1e6856a91041afa529a8be`
- URL: https://github.com/bl4de/ctf/blob/7e48b1a697a898ac7a1e6856a91041afa529a8be/2017/PlaidCTF_2017/zipper/zipper.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
