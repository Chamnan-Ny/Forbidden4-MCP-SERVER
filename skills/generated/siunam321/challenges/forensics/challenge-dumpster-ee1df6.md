---
id: challenge-dumpster-ee1df6
name: DUMPster
description: 26 solves / 775 points Overall difficulty for me (From 1-10 stars): ★★★★★★★★★★
category: forensics
triggers: [dumpster, memory_forensics, crewctf 2023]
tools: [strings, file, volatility, openssl]
artifacts: [.txt, .zip]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: siunam321-ctf-writeups-227319bd5d45
source_type: challenge
version: 1.0.0
level: technique
depends_on: [forensics-category-overview]
references: [skill:forensics-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# DUMPster

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-227319bd5d45.json` (`TECH-1A97B9241AED2D4A`)
**Source validation:** `imported`

## When to use

- DUMPster
- memory_forensics
- CrewCTF 2023

## Steps

### 1. Find the flag

In this challenge, we can download a file: As you can see, it's a memory dump file. We can try to use a memory forensic tool called Volatility. However, I wanna try strings first, which will list out all the ASCII string in the file: Wait... It actually worked? lol So the flag should be: <REDACTED_FLAG>. However, I tried that, and it's wrong. Then, I dumped the .bash_history in the memory dump with the given profile: In here, we can see that the flag.txt is created, shred'ed,

```bash
┌[siunam♥Mercury]-(~/ctf/CrewCTF-2023/Forensics/DUMPster)-[2023.07.08|23:46:34(HKT)]
└> file thc-frn-chall-KhXsy1qlzoSDSF9M.zip
thc-frn-chall-KhXsy1qlzoSDSF9M.zip: Zip archive data, at least v2.0 to extract, compression method=deflate
┌[siunam♥Mercury]-(~/ctf/CrewCTF-2023/Forensics/DUMPster)-[2023.07.08|23:47:03(HKT)]
└> unzip thc-frn-chall-KhXsy1qlzoSDSF9M.zip
Archive:  thc-frn-chall-KhXsy1qlzoSDSF9M.zip
  inflating: Debian_5.10.0-20-amd64_profile.zip
  inflating: memory
┌[siunam♥Mercury]-(~/ctf/CrewCTF-2023/Forensics/DUMPster)-[2023.07.08|23:47:11(HKT)]
└> file *
Debian_5.10.0-20-amd64_profile.zip: Zip archive data, at least v2.0 to extract, compression method=deflate
memory:                             ELF 64-bit LSB core file, x86-64, version 1 (SYSV), SVR4-style
thc-frn-chall-KhXsy1qlzoSDSF9M.zip: Zip archive data, at least v2.0 to extract, compression method=deflate
```

**Expected:** ┌[siunam♥Mercury]-(~/ctf/CrewCTF-2023/Forensics/DUMPster)-[2023.07.09|15:44:24(HKT)] └> python2 /opt/volatility/vol.py --plugin=. --profile=LinuxDebian_5_10_0-20-amd64_profilex64 -f memory linux_enumerate_files [...] 0xffff9dbbddae2ae0 393238 /home/alice/flag.txt.enc [...] ┌[siunam♥Mercury]-(~/ctf/CrewCTF-2023/Forensics/DUMPster)-[2023.07.09|15:45:18(HKT)] └> python2 /opt/volatility/vol.py --plugin=. --profile=LinuxDebian_5_10_0-20-amd64_profilex64 -f memory linux_find_file -i 0xffff9dbbddae2ae0

### 2. Find the flag (command 2)

In this challenge, we can download a file: As you can see, it's a memory dump file. We can try to use a memory forensic tool called Volatility. However, I wanna try strings first, which will list out all the ASCII string in the file: Wait... It actually worked? lol So the flag should be: <REDACTED_FLAG>. However, I tried that, and it's wrong. Then, I dumped the .bash_history in the memory dump with the given profile: In here, we can see that the flag.txt is created, shred'ed,

```bash
┌[siunam♥Mercury]-(~/ctf/CrewCTF-2023/Forensics/DUMPster)-[2023.07.08|23:50:22(HKT)]
└> strings memory | grep -nE 'crew{.*'
222308:crew{k3yc7l_us3r_kk
```

**Expected:** ┌[siunam♥Mercury]-(~/ctf/CrewCTF-2023/Forensics/DUMPster)-[2023.07.09|15:44:24(HKT)] └> python2 /opt/volatility/vol.py --plugin=. --profile=LinuxDebian_5_10_0-20-amd64_profilex64 -f memory linux_enumerate_files [...] 0xffff9dbbddae2ae0 393238 /home/alice/flag.txt.enc [...] ┌[siunam♥Mercury]-(~/ctf/CrewCTF-2023/Forensics/DUMPster)-[2023.07.09|15:45:18(HKT)] └> python2 /opt/volatility/vol.py --plugin=. --profile=LinuxDebian_5_10_0-20-amd64_profilex64 -f memory linux_find_file -i 0xffff9dbbddae2ae0

### 3. Find the flag (command 3)

In this challenge, we can download a file: As you can see, it's a memory dump file. We can try to use a memory forensic tool called Volatility. However, I wanna try strings first, which will list out all the ASCII string in the file: Wait... It actually worked? lol So the flag should be: <REDACTED_FLAG>. However, I tried that, and it's wrong. Then, I dumped the .bash_history in the memory dump with the given profile: In here, we can see that the flag.txt is created, shred'ed,

```bash
┌[siunam♥Mercury]-(~/ctf/CrewCTF-2023/Forensics/DUMPster)-[2023.07.08|23:54:56(HKT)]
└> strings memory | grep -n '' | grep -E '^222308'
222308:crew{k3yc7l_us3r_kk
^C
┌[siunam♥Mercury]-(~/ctf/CrewCTF-2023/Forensics/DUMPster)-[2023.07.08|23:55:00(HKT)]
└> strings memory | grep -n '' | grep -E '^222309'
222309:3y5_are
^C
┌[siunam♥Mercury]-(~/ctf/CrewCTF-2023/Forensics/DUMPster)-[2023.07.08|23:55:02(HKT)]
└> strings memory | grep -n '' | grep -E '^222310'
222310:7_s3cur3}
```

**Expected:** ┌[siunam♥Mercury]-(~/ctf/CrewCTF-2023/Forensics/DUMPster)-[2023.07.09|15:44:24(HKT)] └> python2 /opt/volatility/vol.py --plugin=. --profile=LinuxDebian_5_10_0-20-amd64_profilex64 -f memory linux_enumerate_files [...] 0xffff9dbbddae2ae0 393238 /home/alice/flag.txt.enc [...] ┌[siunam♥Mercury]-(~/ctf/CrewCTF-2023/Forensics/DUMPster)-[2023.07.09|15:45:18(HKT)] └> python2 /opt/volatility/vol.py --plugin=. --profile=LinuxDebian_5_10_0-20-amd64_profilex64 -f memory linux_find_file -i 0xffff9dbbddae2ae0

## Placeholders to review

`HKT`, `LSB`, `SYSV`, `SVR4`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
