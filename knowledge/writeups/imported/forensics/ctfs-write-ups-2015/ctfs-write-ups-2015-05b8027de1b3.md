# Ghost in the Shellcode 2015: Rubicon

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B67B3C871F05FEB2`
> Repository: ctfs/write-ups-2015
> Original path: ghost-in-the-shellcode-2015/forensics/rubicon/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/ghost-in-the-shellcode-2015/forensics/rubicon/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** Ghost In The Shellcode 2015
**Difficulty:** 

## Description

by polym Exracting the given xz compressed file, we receive one file, rubicon: After opening this capture file into wireshark and applying the ftp filter to it, we see this exchange: We notice that an ftp server requires a password for the USER "lolcats" and after exchanging a 16 byte RC4 key, specified after Tx:, the following packets between {target_ip} and {target_ip} seem to be encrypted. We are exporting these packet bytes via wireshark as tx.bin and remove the preceding Tx: with tail -c+4 tx.bin > tx to get the RC4 key to decrypt data coming from {target_ip}. After that, we are extracting the ftp stream up until the last encrypted response packet: Now we are converting the stream to

## Concept

by polym Exracting the given xz compressed file, we receive one file, rubicon: After opening this capture file into wireshark and applying the ftp filter to it, we see this exchange: We notice that an ftp server requires a password for the USER "lolcats" and after exchanging a 16 byte RC4 key, specified after Tx:, the following packets between {target_ip} and {target_ip} seem to be encrypted. We are exporting these packet bytes via wireshark as tx.bin and remove the preceding Tx: with tail -c+4 tx.bin > tx to get the RC4 key to decrypt data coming from {target_ip}. After that, we are extracting the ftp stream up until the last encrypted response packet: Now we are converting the stream to

## Objective

Reproduce the documented solution for Ghost in the Shellcode 2015: Rubicon and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)

## Tools

file, binwalk, wireshark, tcpdump, openssl

## Phases

### analysis: Write-up

by polym Exracting the given xz compressed file, we receive one file, rubicon: After opening this capture file into wireshark and applying the ftp filter to it, we see this exchange: We notice that an ftp server requires a password for the USER "lolcats" and after exchanging a 16 byte RC4 key, specified after Tx:, the following packets between {target_ip} and {target_ip} seem to be encrypted. We are exporting these packet bytes via wireshark as tx.bin and remove the preceding Tx: with tail -c+4

```bash
file rubicon
rubicon: tcpdump capture file (little-endian) - version 2.4 (Ethernet, capture length 65535)
```

**Expected:** we see this exchange: We notice that an ftp server requires a password for the USER "lolcats" and after exchanging a 16 byte RC4 key, specified after Tx:, the following packets between 172.

### analysis: Write-up (command 2)

by polym Exracting the given xz compressed file, we receive one file, rubicon: After opening this capture file into wireshark and applying the ftp filter to it, we see this exchange: We notice that an ftp server requires a password for the USER "lolcats" and after exchanging a 16 byte RC4 key, specified after Tx:, the following packets between {target_ip} and {target_ip} seem to be encrypted. We are exporting these packet bytes via wireshark as tx.bin and remove the preceding Tx: with tail -c+4

Documented artifact:
$ dd if=decrypt of=out.gz bs=1 skip=1015                                                                                 
15727025+0 records in
15727025+0 records out
15727025 bytes transferred in 22.621910 secs (695212 bytes/sec)

**Expected:** we see this exchange: We notice that an ftp server requires a password for the USER "lolcats" and after exchanging a 16 byte RC4 key, specified after Tx:, the following packets between 172.

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `ghost-in-the-shellcode-2015/forensics/rubicon/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/ghost-in-the-shellcode-2015/forensics/rubicon/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
