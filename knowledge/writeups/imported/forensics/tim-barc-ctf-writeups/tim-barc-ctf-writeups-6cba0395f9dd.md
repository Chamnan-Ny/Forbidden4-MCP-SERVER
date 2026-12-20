# cyber defenders xmrig lab

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0744A71535C7F712`
> Repository: tim-barc/ctf_writeups
> Original path: writeups/cyber_defenders_xmrig_lab.pdf
> Source: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_xmrig_lab.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `disk_forensics`
**Platform:** Unknown
**Difficulty:** 

## Description

XMRig Lab Platform: CyberDefenders Category: Endpoint Forensics Difficulty: Medium Tools Used: Linux Command Line Tools, VirusTotal, Photorec Summary: This lab involved analysing a compromised Linux server, analysis of the provided disk image revealed that the threat actor gained access to the environment by brute forcing the root user over SSH. Once in the environment, the threat actor created a new user, escalated privileges by adding it to the sudo group, and attempted to cover their tracks by deleting bash history and authentication logs. Persistence was achieved through a malicious cronjob that executed an ELF binary hourly, which was later attributed to be an XMRig cryptocurrency miner. Further analysis using file recovery techniques uncovered evidence of how the miner was downloaded, how sensitive files like /etc/passwd were exfiltrated, and how the sudoers file was configured to

## Concept

XMRig Lab Platform: CyberDefenders Category: Endpoint Forensics Difficulty: Medium Tools Used: Linux Command Line Tools, VirusTotal, Photorec Summary: This lab involved analysing a compromised Linux server, analysis of the provided disk image revealed that the threat actor gained access to the environment by brute forcing the root user over SSH. Once in the environment, the threat actor created a new user, escalated privileges by adding it to the sudo group, and attempted to cover their tracks by deleting bash history and authentication logs. Persistence was achieved through a malicious cronjob that executed an ELF binary hourly, which was later attributed to be an XMRig cryptocurrency miner. Further analysis using file recovery techniques uncovered evidence of how the miner was downloaded, how sensitive files like /etc/passwd were exfiltrated, and how the sudoers file was configured to

## Objective

Reproduce the documented solution for cyber defenders xmrig lab and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- TLDR:
- TLDR: (command 2)
- TLDR: (command 3)
- TDLR:

## Tools

curl, wget, strings, file, photorec

## Phases

### analysis: TLDR:

Begin by mounting the disk image, after doing so, investigate the .bash_history file for the ubuntu user. Let’s begin by mounting the disk image. First, we need to create a directory to hold the mounted image, in my case, I called it lab and placed it within the mnt directory: • Then execute the following commands: • Associates the disk image with a loop device, allowing partition-level access. • Lists the partitions on the disk image: • Mounts the second partition to /mnt/lab (the mount point w

```bash
sudo mkdir /mnt/lab
```

**Expected:** o
...
o
...
o
...
o
...
o
...
o
...
o
...
o

### analysis: TLDR: (command 2)

Begin by mounting the disk image, after doing so, investigate the .bash_history file for the ubuntu user. Let’s begin by mounting the disk image. First, we need to create a directory to hold the mounted image, in my case, I called it lab and placed it within the mnt directory: • Then execute the following commands: • Associates the disk image with a loop device, allowing partition-level access. • Lists the partitions on the disk image: • Mounts the second partition to /mnt/lab (the mount point w

```bash
sudo losetup –find –partscan
```

**Expected:** o
...
o
...
o
...
o
...
o
...
o
...
o
...
o

### analysis: TLDR: (command 3)

Begin by mounting the disk image, after doing so, investigate the .bash_history file for the ubuntu user. Let’s begin by mounting the disk image. First, we need to create a directory to hold the mounted image, in my case, I called it lab and placed it within the mnt directory: • Then execute the following commands: • Associates the disk image with a loop device, allowing partition-level access. • Lists the partitions on the disk image: • Mounts the second partition to /mnt/lab (the mount point w

```bash
sudo fdisk -l /dev/loop13
```

**Expected:** o
...
o
...
o
...
o
...
o
...
o
...
o
...
o

### analysis: TDLR:

Hash the file identified in the cronjob, upon submitting it to VirusTotal you will see that it is categorised as a miner. As identified in the previous question, we found a suspicious file located at /tmp/backup.elf. To compute the MD5 hash of this file, we can use the md5sum command: • Submitting this hash to VirusTotal, we can see that it’s categorised as a miner: Answer: d25208063842ebf39e092d55e033f9e2 Knowing the original name of a malicious file helps link it to known malware families and

**Expected:** md5sum

## Source

- Repository: `tim-barc/ctf_writeups`
- Path: `writeups/cyber_defenders_xmrig_lab.pdf`
- Commit: `0dde10d9fa516621040828b60a2a91584ba07515`
- URL: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_xmrig_lab.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
