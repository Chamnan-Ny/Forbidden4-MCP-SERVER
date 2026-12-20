# CSCBE24 - Bad Ransomware

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-69615B4A93B40CBB`
> Repository: url/bytebl33d-github-io-d82656afd7
> Original path: https://bytebl33d.github.io/writeups/ctf/cscbe-bad-ransomware/
> Source: https://bytebl33d.github.io/writeups/ctf/cscbe-bad-ransomware/
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `malware_analysis`
**Platform:** Unknown
**Difficulty:** 

## Description

A cookie factory was attacked by the “Bad Ransomware!” ransomware gang. All their cookie recipes have been encrypted. It is your job to recover the cookie recipes! You have one advantage: you know that the cryptographic design of their ransomware application is flawed. Good luck!

## Concept

A cookie factory was attacked by the “Bad Ransomware!” ransomware gang. All their cookie recipes have been encrypted. It is your job to recover the cookie recipes! You have one advantage: you know that the cryptographic design of their ransomware application is flawed. Good luck!

## Objective

Reproduce the documented solution for CSCBE24 - Bad Ransomware and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Identifying Plaintext
- Identifying Plaintext (command 2)
- Identifying Plaintext (command 3)

## Tools

python, file

## Phases

### exploitation: Solution

We are given a Zip file encrypted by the "Bad Ransomware!" gang. Looking through the file we can see that it is not completely encrypted. Based on the ZIPDIRRECORD we can make out that there are several TXT files present. This could mean that only the ZIPFILE records are encrypted. Additionally, we know that the gang uses a weak cryptographic design for their ransomware, so it shouldn't be hard to break once we understand how it works. At the end of the file, we see the following comment that al

Documented artifact:
RANSOMWARE_METADATA#WBhPcQWtzGyyqIKbcTDajg==#2D2D2D2D2D424547494E20525341205055424C4943204B45592D
......
078B92A4793#0:256#832:256#1664:256#2496:256#3328:256#4160:256#4992:256#5824:256#6656:256#7488:256

**Expected:** we see the following comment that also contains some markers: It appears that the malware tries to split the file into several blocks and then encrypts them.

### analysis: Identifying Plaintext

A Zip file usually contains local file headers with information about the file such as the comment, file size, file name, optional "extra" data fields, and then the possibly compressed or encrypted file data. The ZIPDIRRECORD also contains some of this information (i.e. the file name). To perform a KPA we need enough plaintext, longer than the key used to encrypt the file, to decrypt it. The local file header has the following structure: We know that inside the zip file we have several TXT files

Documented artifact:
$ touch plaintext
$ hexedit plaintext
0C 00 00 00  72 65 70 6F  72 74 2D 31  2E 74 78 74

**Expected:** [Signature][version]...[file name length][extra field length][file name]...

### analysis: Identifying Plaintext (command 2)

A Zip file usually contains local file headers with information about the file such as the comment, file size, file name, optional "extra" data fields, and then the possibly compressed or encrypted file data. The ZIPDIRRECORD also contains some of this information (i.e. the file name). To perform a KPA we need enough plaintext, longer than the key used to encrypt the file, to decrypt it. The local file header has the following structure: We know that inside the zip file we have several TXT files

Documented artifact:
$ head -c 256 cookies.zip.Encrypted > block0
$ python3 xor-kpa.py plaintext block0
No key found

**Expected:** [Signature][version]...[file name length][extra field length][file name]...

### analysis: Identifying Plaintext (command 3)

A Zip file usually contains local file headers with information about the file such as the comment, file size, file name, optional "extra" data fields, and then the possibly compressed or encrypted file data. The ZIPDIRRECORD also contains some of this information (i.e. the file name). To perform a KPA we need enough plaintext, longer than the key used to encrypt the file, to decrypt it. The local file header has the following structure: We know that inside the zip file we have several TXT files

Documented artifact:
0C 00 00 00  72 65 70 6F  72 74 2D 31  2E 74 78 74  55 54

**Expected:** [Signature][version]...[file name length][extra field length][file name]...

### exploitation: Decryption

We can now decrypt the file by applying the XOR with the key we found on the first 256 bytes for every block. First, we need to split the original encrypted zip file so we can more easily extract the encrypted data. This will generate 14 files with a size of 832 bytes but we can remove the last 3 files and everything after the METADATA of the 11th file, since this doesn't contain any encrypted data. We should now have 10 encrypted blocks numbered from 0x00 to 0x09 where the first 256 bytes are e

Documented artifact:
$ split -b 832 cookies.zip.Encrypted -d

**Expected:** gives us the original zip file.

### exploitation: Decryption (command 2)

We can now decrypt the file by applying the XOR with the key we found on the first 256 bytes for every block. First, we need to split the original encrypted zip file so we can more easily extract the encrypted data. This will generate 14 files with a size of 832 bytes but we can remove the last 3 files and everything after the METADATA of the 11th file, since this doesn't contain any encrypted data. We should now have 10 encrypted blocks numbered from 0x00 to 0x09 where the first 256 bytes are e

```bash
python3 xor-kpa.py -x x00 key | head -c 256 > 0 && tail -c 576 x00 >> 0
```

**Expected:** gives us the original zip file.

### exploitation: Decryption (command 3)

We can now decrypt the file by applying the XOR with the key we found on the first 256 bytes for every block. First, we need to split the original encrypted zip file so we can more easily extract the encrypted data. This will generate 14 files with a size of 832 bytes but we can remove the last 3 files and everything after the METADATA of the 11th file, since this doesn't contain any encrypted data. We should now have 10 encrypted blocks numbered from 0x00 to 0x09 where the first 256 bytes are e

Documented artifact:
$ head -c 50 report-1.txt
Est lectus <REDACTED_FLAG> nunc curabitur

**Expected:** gives us the original zip file.

## Source

- Repository: `url/bytebl33d-github-io-d82656afd7`
- Path: `https://bytebl33d.github.io/writeups/ctf/cscbe-bad-ransomware/`
- Commit: ``
- URL: https://bytebl33d.github.io/writeups/ctf/cscbe-bad-ransomware/

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
