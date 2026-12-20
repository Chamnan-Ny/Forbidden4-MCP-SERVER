# ASIS Quals CTF 2015: Zrypt

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8DE137EB88DB008A`
> Repository: ctfs/write-ups-2015
> Original path: asis-quals-ctf-2015/forensic/zrypt/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/asis-quals-ctf-2015/forensic/zrypt/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** Asis Quals CTF 2015
**Difficulty:** 

## Description

by polym This writeup is based on following writeups: For more information on pkcrack, on why this works and for a more detailed write-up, please read the write-ups mentioned above. We are given a xz compressed pcap traffic dump that we first decompress using unxz and then open with wireshark. Looking at the HTTP packets, we see seven GET HTTP requests to the host a.asis.io: BOQqupmS E0frzRAi EO4qqhn8 EX8UPdUb VuwP09eM YupE1RB8 xnCub4eW Trying to export the Objects (File->Export Objects->HTTP...) did not work in my case (OS X), so I had to manually save them by following the TCP Stream (Analyze->Follow->TCP Stream) and then save the packet as a binary data (Show data as RAW, then Save as...)

## Concept

by polym This writeup is based on following writeups: For more information on pkcrack, on why this works and for a more detailed write-up, please read the write-ups mentioned above. We are given a xz compressed pcap traffic dump that we first decompress using unxz and then open with wireshark. Looking at the HTTP packets, we see seven GET HTTP requests to the host a.asis.io: BOQqupmS E0frzRAi EO4qqhn8 EX8UPdUb VuwP09eM YupE1RB8 xnCub4eW Trying to export the Objects (File->Export Objects->HTTP...) did not work in my case (OS X), so I had to manually save them by following the TCP Stream (Analyze->Follow->TCP Stream) and then save the packet as a binary data (Show data as RAW, then Save as...)

## Objective

Reproduce the documented solution for ASIS Quals CTF 2015: Zrypt and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

file, wireshark

## Phases

### analysis: Write-up

by polym This writeup is based on following writeups: For more information on pkcrack, on why this works and for a more detailed write-up, please read the write-ups mentioned above. We are given a xz compressed pcap traffic dump that we first decompress using unxz and then open with wireshark. Looking at the HTTP packets, we see seven GET HTTP requests to the host a.asis.io: BOQqupmS E0frzRAi EO4qqhn8 EX8UPdUb VuwP09eM YupE1RB8 xnCub4eW Trying to export the Objects (File->Export Objects->HTTP...

```bash
file *
BOQqupmS: Zip archive data, at least v2.0 to extract
E0frzRAi: Zip archive data, at least v2.0 to extract
EO4qqhn8: Zip archive data, at least v2.0 to extract
EX8UPdUb: Zip archive data, at least v2.0 to extract
VuwP09eM: Zip archive data, at least v2.0 to extract
YupE1RB8: Zip archive data, at least v2.0 to extract
xnCub4eW: Zip archive data, at least v2.0 to extract
sha256 *
3a4751eaeecd1be4624e378db9ed8dbff55bc290f01ffeab06ec2f90d71dc65c  BOQqupmS
7e55684baa112ed2b053fc351fae1fe8a1c59ea5efe995a80f76ecef60ff2461  E0frzRAi
66a2cc46df3910b6a4c9a234c4fdbefe6ff1473479f5bb09b3e5eb24442aa9f4  EO4qqhn8
8e8576584c5576b968e8f327a99a63b11cc9eaff2dbd7c3dbc2e0cb85ac957bc  EX8UPdUb
7667d3eabaade9d66f0228c7eeda9f41a52c106ee04b0b7af7d9a409648707cc  VuwP09eM
a61c419281ea93dee466e8ac1947fc51be801d28ce776d4162a8b2479f0f6c72  YupE1RB8
f4a6f087f6dc4cde6c6c245f58489cd23d80848de267c7d6319494a61bbf9224  xnCub4eW
ll -Sr | awk '{print $9}' | grep -v '\.' | while read line; do [[ ! -z "$line" ]] && zipinfo "$line"; done
Archive:  VuwP09eM   91319 bytes   2 files
-rwxrw-rw-  3.0 unx    90927 BX defN 13-Apr-15 13:50 9Ux)@Zzr1h03PA#p&#u~JWWgUtpF
-rwxrw-rw-  3.0 unx       38 TX stor 13-Apr-15 12:53 flag.txt
2 files, 90965 bytes uncompressed, 90779 bytes compressed:  0.2%
Archive:  EO4qqhn8   293764 bytes   2 files
-rwxrw-rw-  3.0 unx   202671 BX defN 13-Apr-15 13:06 7^&V8S(J63s$K9csDk~xaFRDGK&Z
-rwxrw-rw-  3.0 unx    90927 BX defN 13-Apr-15 13:50 %dQ+skWS84uT#KSKY1uND$v+
2 files, 293598 bytes uncompressed, 293176 bytes compressed:  0.1%
Archive:  YupE1RB8   518532 bytes   2 files
-rwxrw-rw-  3.0 unx   315786 BX defN 13-Apr-15 13:06 e7m1Jy+#%H!%bBD1FvCB)m!JM0gE
-rwxrw-rw-  3.0 unx   202671 BX defN 13-Apr-15 13:06 fU2G8r)1DD2QQ_xNWuclyde#
2 files, 518457 bytes uncompressed, 517944 bytes compressed:  0.1%
Archive:  EX8UPdUb   810609 bytes   2 files
-rwxrw-rw-  3.0 unx   494676 BX defN 13-Apr-15 13:50 7U0(ZB%8AFX8pd!9FN~v1fePI@s
-rwxrw-rw-  3.0 unx   315786 BX defN 13-Apr-15 13:06 l@IqLO0zJkujH0h3Fj#Ztp!m
2 files, 810462 bytes uncompressed, 810024 bytes compressed:  0.1%
Archive:  BOQqupmS   1098688 bytes   2 files
-rwxrw-rw-  3.0 unx   605502 BX defN 13-Apr-15 13:50 JxdIs^43_74nc-1h3WGphjSUGigLPl
-rwxrw-rw-  3.0 unx   494676 BX defN 13-Apr-15 13:50 fIIutQ+18TE0*Odi*XxM
2 files, 1100178 bytes uncompressed, 1098106 bytes compressed:  0.2%
Archive:  E0frzRAi   2372707 bytes   2 files
-rwxrw-rw-  3.0 unx  1793362 BX defN 15-Apr-15 10:29 cohaxOTDL4Iy4sK7DWFU6Mw6
-rwxrw-rw-  3.0 unx   605502 BX defN 13-Apr-15 13:50 Yy#FoK+YmAgM0#4*C2^i+WWA
2 files, 2398864 bytes uncompressed, 2372131 bytes compressed:  1.1%
Archive:  xnCub4eW   4494528 bytes   2 files
-rwxrw-rw-  3.0 unx  2731504 BX defN  8-Apr-15 08:32 317fc6d41e3d0f79f3e9c470cda48f52a7168c6f
-rwxrw-rw-  3.0 unx  1793362 BX defN 15-Apr-15 10:29 2VT&Wb!XJ0dzG7JyvyH-II#J
2 files, 4524866 bytes uncompressed, 4493994 bytes compressed:  0.7%
```

**Expected:** $ pkcrack -p out/c0d2dbb60f18f74c239cd17199e74979 -c 317fc6d41e3d0f79f3e9c470cda48f52a7168c6f -P xnCub4eW_plain.zip -d xnCub4eW_decrypted.zip -C xnCub4eW
Files read. Starting stage 1 on Sat Jan  2 21:23:45 2016
Generating 1st generation of possible key2_2725465 values...done.
Found 4194304 possible key2-values.
Now we're trying to reduce these...
Lowest number: 959 values at offset 2722246
Lowest number: 934 values at offset 2722244
[...]
Lowest number: 101 values at offset 2689992
Lowest number: 97 values at offset 2689991
Done. Left with 97 possible Values. bestOffset is 2689991.
Stage 1 completed. Starting stage 2 on Sat Jan  2 21:23:59 2016
Ta-daaaaa! key0=70a8cda4, key1=547222ce, key2=4c7d562e
Probabilistic test succeeded for 35479 bytes.
Ta-daaaaa! key0=70a8cda4, key1=547222ce, key2=4c7d562e
Probabilistic test succeeded for 35479 bytes.
Ta-daaaaa! key0=70a8cda4, key1=547222ce, key2=4c7d562e
Probabilistic test succeeded for 35479 bytes.
Ta-daaaaa! key0=70a8cda4, key1=547222ce, key
...
$ pkcrack -p '2VT&Wb!XJ0dzG7JyvyH-II#J' -c 'cohaxOTDL4Iy4sK7DWFU6Mw6' -P xnCub4eW_decrypted.zip -d E0frzRAi_decrypted -C E0frzRAi
Files read. Starting stage 1 on Sat Jan  2 21:34:49 2016
Generati

### analysis: Write-up (command 2)

by polym This writeup is based on following writeups: For more information on pkcrack, on why this works and for a more detailed write-up, please read the write-ups mentioned above. We are given a xz compressed pcap traffic dump that we first decompress using unxz and then open with wireshark. Looking at the HTTP packets, we see seven GET HTTP requests to the host a.asis.io: BOQqupmS E0frzRAi EO4qqhn8 EX8UPdUb VuwP09eM YupE1RB8 xnCub4eW Trying to export the Objects (File->Export Objects->HTTP...

```bash
7z x c0d2dbb60f18f74c239cd17199e74979.zip -oout

7-Zip [64] 9.20  Copyright (c) 1999-2010 Igor Pavlov  2010-11-18
p7zip Version 9.20 (locale=utf8,Utf16=on,HugeFiles=on,8 CPUs)

Processing archive: c0d2dbb60f18f74c239cd17199e74979.zip

file out/c0d2dbb60f18f74c239cd17199e74979
already exists. Overwrite with
c0d2dbb60f18f74c239cd17199e74979?
(Y)es / (N)o / (A)lways / (S)kip all / A(u)to rename all / (Q)uit? Y
Extracting  c0d2dbb60f18f74c239cd17199e74979
Enter password (will not be echoed) :

Everything is Ok

Size:       2731504
Compressed: 2725696
sha1 out/c0d2dbb60f18f74c239cd17199e74979
317fc6d41e3d0f79f3e9c470cda48f52a7168c6f  out/c0d2dbb60f18f74c239cd17199e74979
```

**Expected:** $ pkcrack -p out/c0d2dbb60f18f74c239cd17199e74979 -c 317fc6d41e3d0f79f3e9c470cda48f52a7168c6f -P xnCub4eW_plain.zip -d xnCub4eW_decrypted.zip -C xnCub4eW
Files read. Starting stage 1 on Sat Jan  2 21:23:45 2016
Generating 1st generation of possible key2_2725465 values...done.
Found 4194304 possible key2-values.
Now we're trying to reduce these...
Lowest number: 959 values at offset 2722246
Lowest number: 934 values at offset 2722244
[...]
Lowest number: 101 values at offset 2689992
Lowest number: 97 values at offset 2689991
Done. Left with 97 possible Values. bestOffset is 2689991.
Stage 1 completed. Starting stage 2 on Sat Jan  2 21:23:59 2016
Ta-daaaaa! key0=70a8cda4, key1=547222ce, key2=4c7d562e
Probabilistic test succeeded for 35479 bytes.
Ta-daaaaa! key0=70a8cda4, key1=547222ce, key2=4c7d562e
Probabilistic test succeeded for 35479 bytes.
Ta-daaaaa! key0=70a8cda4, key1=547222ce, key2=4c7d562e
Probabilistic test succeeded for 35479 bytes.
Ta-daaaaa! key0=70a8cda4, key1=547222ce, key
...
$ pkcrack -p '2VT&Wb!XJ0dzG7JyvyH-II#J' -c 'cohaxOTDL4Iy4sK7DWFU6Mw6' -P xnCub4eW_decrypted.zip -d E0frzRAi_decrypted -C E0frzRAi
Files read. Starting stage 1 on Sat Jan  2 21:34:49 2016
Generati

### analysis: Write-up (command 3)

by polym This writeup is based on following writeups: For more information on pkcrack, on why this works and for a more detailed write-up, please read the write-ups mentioned above. We are given a xz compressed pcap traffic dump that we first decompress using unxz and then open with wireshark. Looking at the HTTP packets, we see seven GET HTTP requests to the host a.asis.io: BOQqupmS E0frzRAi EO4qqhn8 EX8UPdUb VuwP09eM YupE1RB8 xnCub4eW Trying to export the Objects (File->Export Objects->HTTP...

```bash
zip xnCub4eW_plain.zip out/c0d2dbb60f18f74c239cd17199e74979
  adding: out/c0d2dbb60f18f74c239cd17199e74979 (deflated 0%)
zipinfo xnCub4eW_plain.zip
Archive:  xnCub4eW_plain.zip   2725676 bytes   1 file
-rw-r--r--  3.0 unx  2731504 bx defN  8-Apr-15 11:02 out/c0d2dbb60f18f74c239cd17199e74979
1 file, 2731504 bytes uncompressed, 2725454 bytes compressed:  0.2%
```

**Expected:** $ pkcrack -p out/c0d2dbb60f18f74c239cd17199e74979 -c 317fc6d41e3d0f79f3e9c470cda48f52a7168c6f -P xnCub4eW_plain.zip -d xnCub4eW_decrypted.zip -C xnCub4eW
Files read. Starting stage 1 on Sat Jan  2 21:23:45 2016
Generating 1st generation of possible key2_2725465 values...done.
Found 4194304 possible key2-values.
Now we're trying to reduce these...
Lowest number: 959 values at offset 2722246
Lowest number: 934 values at offset 2722244
[...]
Lowest number: 101 values at offset 2689992
Lowest number: 97 values at offset 2689991
Done. Left with 97 possible Values. bestOffset is 2689991.
Stage 1 completed. Starting stage 2 on Sat Jan  2 21:23:59 2016
Ta-daaaaa! key0=70a8cda4, key1=547222ce, key2=4c7d562e
Probabilistic test succeeded for 35479 bytes.
Ta-daaaaa! key0=70a8cda4, key1=547222ce, key2=4c7d562e
Probabilistic test succeeded for 35479 bytes.
Ta-daaaaa! key0=70a8cda4, key1=547222ce, key2=4c7d562e
Probabilistic test succeeded for 35479 bytes.
Ta-daaaaa! key0=70a8cda4, key1=547222ce, key
...
$ pkcrack -p '2VT&Wb!XJ0dzG7JyvyH-II#J' -c 'cohaxOTDL4Iy4sK7DWFU6Mw6' -P xnCub4eW_decrypted.zip -d E0frzRAi_decrypted -C E0frzRAi
Files read. Starting stage 1 on Sat Jan  2 21:34:49 2016
Generati

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `asis-quals-ctf-2015/forensic/zrypt/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/asis-quals-ctf-2015/forensic/zrypt/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
