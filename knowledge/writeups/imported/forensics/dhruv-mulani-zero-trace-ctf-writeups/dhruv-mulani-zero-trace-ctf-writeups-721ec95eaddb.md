# Whisper Twice — CTF Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-00AB338C946D8230`
> Repository: DHRUV-MULANI/zero-trace-ctf-writeups
> Original path: Whisper_Twice/whisper_twice_writeup.md
> Source: https://github.com/DHRUV-MULANI/zero-trace-ctf-writeups/blob/1d1ac62c4855690109197871d1eea9d5e4b35b71/Whisper_Twice/whisper_twice_writeup.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `disk_forensics`
**Platform:** Unknown
**Difficulty:** 

## Description

A drive was pulled from an air-gapped lab. The operator ran rm and shut the machine down. Everything he exfiltrated left as DNS chatter. Everything he stored is "gone". Three hosts were talking that night. Only one of them was telling the truth. 💡 Hint: Two of the three vaults open, but only one picture tells the truth We receive a single file: 1792935412801_evidence_img.gz The challenge has four layers: 1. A forensic disk image (ext4) with a deleted file 2. A PCAP of DNS traffic carrying a covert beacon 3. Encrypted vaults hidden in the raw image 4. Audio steganography inside the decrypted WAV files

## Concept

Reproduce the documented solution for Whisper Twice — CTF Writeup and recover the flag.

## Objective

Reproduce the documented solution for Whisper Twice — CTF Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 9/10 snippets parsed; none executed.

## Indicators

- 2. First Look — What Do We Have?
- 3.1 Decompressing and Identifying the Image
- 3.2 Mounting / Exploring with debugfs
- 3.3 Recovering Deleted Files

## Tools

python, file

## Phases

### analysis: 2. First Look — What Do We Have?

The uploaded file is a gzip archive. The filename suffix _evidence_img.gz strongly hints at a disk image. Standard approach: decompress, file to identify, then plan. Original file was named evidence.img. The modification timestamp (2026-10-20 04:15:15 UTC) will turn out to match every inode in the image — the operator created this image right before wiping.

```bash
stat -c '%s bytes' 1792935412801_evidence_img.gz
# 1224477 bytes

file 1792935412801_evidence_img.gz
# gzip compressed data, was "evidence.img", last modified: Tue Oct 20 04:15:15 2026
```

### analysis: 3.1 Decompressing and Identifying the Image

We have a 24 MB ext4 filesystem labelled EVIDENCE. It is not mounted anywhere, so we work on it directly with debugfs — the safest read-only tool for this scenario, and available without root.

```bash
zcat 1792935412801_evidence_img.gz > evidence.img
file evidence.img
# Linux rev 1.0 ext4 filesystem data, UUID=b2e030e6-9628-4d5e-b8ef-21aed4e6f2db,
# volume name "EVIDENCE" (extents) (64bit) (large files) (huge files)
```

### analysis: 3.2 Mounting / Exploring with debugfs

Four live files under /home/op. The user is named op (operator).

```bash
debugfs -R "ls -l" evidence.img
#       2   40755 (2)      0      0    1024  .
#       2   40755 (2)      0      0    1024  ..
#      11   40700 (2)      0      0   12288  lost+found
#      13   40755 (2)   1000   1000    1024  home

debugfs -R "ls -l /home" evidence.img
#      13   40755 (2)   1000   1000    1024  .
#       2   40755 (2)      0      0    1024  ..
#      14   40755 (2)   1000   1000    1024  op

debugfs -R "ls -l /home/op" evidence.img
#      14   40755 (2)   1000   1000    1024  .
#      13   40755 (2)   1000   1000    1024  ..
#      15  100644 (1)   1000   1000      48  .bash_history
#      16  100644 (1)   1000   1000  119446  capture.pcap
#      17  100644 (1)   1000   1000     475  lab_notes.txt
#      18  100644 (1)   1000   1000      84  notes_old.txt
```

### exploitation: 3.3 Recovering Deleted Files

A key feature of debugfs is lsdel, which lists deleted inodes that still have their block pointers intact: Inode 19, deleted at 04:15:15 (one second after the image's create time), is 1,172,415 bytes — roughly 1.1 MB. This is the vault.bin that .bash_history tells us the operator deleted: We dump it with debugfs: The first few bytes look like binary noise, which is expected — it is an encrypted blob, not a filesystem or executable. We save it and come back later. The block extents for inode 19 a

```bash
debugfs -R "lsdel" evidence.img
#  Inode  Owner  Mode    Size        Blocks   Time deleted
#     19   1000 100644  1172415   1145/  1145  Tue Oct 20 04:15:15 2026
# 1 deleted inodes found.
```

### exploitation: 3.3 Recovering Deleted Files (command 2)

A key feature of debugfs is lsdel, which lists deleted inodes that still have their block pointers intact: Inode 19, deleted at 04:15:15 (one second after the image's create time), is 1,172,415 bytes — roughly 1.1 MB. This is the vault.bin that .bash_history tells us the operator deleted: We dump it with debugfs: The first few bytes look like binary noise, which is expected — it is an encrypted blob, not a filesystem or executable. We save it and come back later. The block extents for inode 19 a

```bash
ls
cd /tmp
rm -f vault.bin
sudo shutdown -h now
```

### exploitation: 3.3 Recovering Deleted Files (command 3)

A key feature of debugfs is lsdel, which lists deleted inodes that still have their block pointers intact: Inode 19, deleted at 04:15:15 (one second after the image's create time), is 1,172,415 bytes — roughly 1.1 MB. This is the vault.bin that .bash_history tells us the operator deleted: We dump it with debugfs: The first few bytes look like binary noise, which is expected — it is an encrypted blob, not a filesystem or executable. We save it and come back later. The block extents for inode 19 a

```bash
debugfs -R "dump  vault_recovered.bin" evidence.img
file vault_recovered.bin
# DOS executable (COM)  ← debugfs dumps raw blocks; file(1) sees random bytes
```

### analysis: 3.4 Reading the Surviving Files

We dump all four live files and read them: .bash_history: The operator worked in /tmp, deleted vault.bin, and powered off. Simple and clean. The vault was in /tmp, which is why there is no live inode for it under a home directory path. notes_old.txt: This is a red herring / dead end — an old protocol the operator abandoned. I initially tried to implement this (see §4.3 below). lab_notes.txt — the critical document: This one note specifies the entire protocol chain. Let's break it down: The phras

```bash
debugfs -R "dump /home/op/.bash_history .bash_history" evidence.img
debugfs -R "dump /home/op/lab_notes.txt lab_notes.txt" evidence.img
debugfs -R "dump /home/op/notes_old.txt notes_old.txt" evidence.img
debugfs -R "dump /home/op/capture.pcap capture.pcap" evidence.img
```

### analysis: 3.4 Reading the Surviving Files (command 2)

We dump all four live files and read them: .bash_history: The operator worked in /tmp, deleted vault.bin, and powered off. Simple and clean. The vault was in /tmp, which is why there is no live inode for it under a home directory path. notes_old.txt: This is a red herring / dead end — an old protocol the operator abandoned. I initially tried to implement this (see §4.3 below). lab_notes.txt — the critical document: This one note specifies the entire protocol chain. Let's break it down: The phras

```bash
ls
cd /tmp
rm -f vault.bin
sudo shutdown -h now
```

### analysis: 3.4 Reading the Surviving Files (command 3)

We dump all four live files and read them: .bash_history: The operator worked in /tmp, deleted vault.bin, and powered off. Simple and clean. The vault was in /tmp, which is why there is no live inode for it under a home directory path. notes_old.txt: This is a red herring / dead end — an old protocol the operator abandoned. I initially tried to implement this (see §4.3 below). lab_notes.txt — the critical document: This one note specifies the entire protocol chain. Let's break it down: The phras

Documented artifact:
old scheme (abandoned): stride 5 from 512, key = md5(word), plain NRZ gaps 0.2/0.55

### analysis: 4.1 Initial Triage

We parse the pcap manually in Python (no Scapy available in this environment, just the standard library): Total packets: 1,269 Three source IPs: {target_ip}, {target_ip}, {target_ip} Query breakdown per host: The noise domains (mail.corp.local, time.example.org, ntp.pool.net, wpad.corp.local, cdn-sync.net) are cover traffic — they appear on every host with similar counts. The beacon domains are the outliers: .5 and .6: update.cdn-sync.net (~285–295 queries each) .7: telemetry.cdn-sync.net (~289 que

```bash
file capture.pcap
# pcap capture file, microsecond ts (little-endian) - version 2.4 (Ethernet, capture length 65535)
```

### analysis: 4.1 Initial Triage (command 2)

We parse the pcap manually in Python (no Scapy available in this environment, just the standard library): Total packets: 1,269 Three source IPs: {target_ip}, {target_ip}, {target_ip} Query breakdown per host: The noise domains (mail.corp.local, time.example.org, ntp.pool.net, wpad.corp.local, cdn-sync.net) are cover traffic — they appear on every host with similar counts. The beacon domains are the outliers: .5 and .6: update.cdn-sync.net (~285–295 queries each) .7: telemetry.cdn-sync.net (~289 que

```python
import struct, collections

d = open('capture.pcap', 'rb').read()
off = 24  # global header is 24 bytes
rows = []
while off H', p[42:44])[0]
    # parse QNAME at byte 54
    i = 54; parts = []
    while p[i]:
        l = p[i]; parts.append(p[i+1:i+1+l].decode()); i += l + 1
    rows.append((ts + us/1e6, ip, dns_id, '.'.join(parts)))
```

### analysis: 4.2 Identifying the Beacon Traffic

lab_notes.txt says the beacon is encoded in DNS inter-query timing gaps. The gap distribution for each host's beacon stream looks like: There are clearly only two gap classes, which is exactly what Manchester encoding needs. The spread within each class (~0.06 s) is timing jitter.

**Expected:** sorted unique gaps (sample):
[0.27, 0.28, 0.29, 0.30, 0.31, 0.32, 0.33,   ← "short" gaps (~0.27–0.33 s)
 0.42, 0.43, 0.44, 0.45, 0.46, 0.47, 0.48]   ← "long" gaps (~0.42–0.48 s)

## Source

- Repository: `DHRUV-MULANI/zero-trace-ctf-writeups`
- Path: `Whisper_Twice/whisper_twice_writeup.md`
- Commit: `1d1ac62c4855690109197871d1eea9d5e4b35b71`
- URL: https://github.com/DHRUV-MULANI/zero-trace-ctf-writeups/blob/1d1ac62c4855690109197871d1eea9d5e4b35b71/Whisper_Twice/whisper_twice_writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
