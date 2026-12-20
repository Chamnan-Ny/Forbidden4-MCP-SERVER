---
id: challenge-encrypt10n-6a351a
name: Encrypt10n
description: 73 solves / 100 points Overall difficulty for me (From 1-10 stars): ★★☆☆☆☆☆☆☆☆
category: forensics
triggers: [encrypt10n, memory_forensics, crewctf 2023]
tools: [file, volatility, john]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: siunam321-ctf-writeups-0aaf878603e3
source_type: challenge
version: 1.0.0
level: technique
depends_on: [forensics-category-overview]
references: [skill:forensics-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Encrypt10n

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-0aaf878603e3.json` (`TECH-091E6B58B4C9DA66`)
**Source validation:** `imported`

## When to use

- Encrypt10n
- memory_forensics
- CrewCTF 2023

## Steps

### 1. Find the flag

In this challenge, we can download a file: As you can see, the flag file is just some raw bytes. Based on the previous part, the flag file should be encrypted with TrueCrypt. So, we can use truecrypt2john to crack it: Can confirm the password is Strooooong_Passwword. To decrypt the file file, we can use cryptsetup. (All steps are from https://kenfavors.com/code/how-to-open-a-truecrypt-container-using-cryptsetup/) Open the encrypted file container: Note: The first flag is the encrypted flag file,

```bash
┌[siunam♥Mercury]-(~/ctf/CrewCTF-2023/Forensics/Encrypt10n)-[2023.07.08|21:21:39(HKT)]
└> ls -lah flag && file flag
-rw-r--r-- 1 siunam nam 10M Jul  8 21:18 flag
flag: data
┌[siunam♥Mercury]-(~/ctf/CrewCTF-2023/Forensics/Encrypt10n)-[2023.07.08|21:21:52(HKT)]
└> head -n 3 flag
K��3-��J,K�}��W��)29[|d ���C�6k��A�~�)���DA29Kw����`�u���6�B�?}����0e�]UbƢLj���!�!w.�W|z�'���;������1��F�-��q�y����ԝD&�o�e�{J#�%�|���\D�����&��%+}����ʖ�V��vl˾�����4���_ ���P:���o�P���=Βr��s�XD��av闐�L��j� �1og���@��ye�e{�
��p4�~,�dшkٙ�s�5��܏��:�y��rН�����l|�2�=J�?�[�Θ��n���vZލ�����Q����"�����{���Ǜ�JA�6��o���3��_����./6����F�ܽ
����/��е�`�����ɍ�Z$����>K�P~ꦓh������N�:�6�/��;{$^���SԮ�ɒ|��S�����^z�'DJQ7�N�Xl��M�3ơ\���لj�>���q�
```

**Expected:** ┌[siunam♥Mercury]-(~/ctf/CrewCTF-2023/Forensics/Encrypt10n)-[2023.07.08|21:20:00(HKT)] └> truecrypt2john flag > flag.truecrypt ┌[siunam♥Mercury]-(~/ctf/CrewCTF-2023/Forensics/Encrypt10n)-[2023.07.08|21:20:07(HKT)] └> john --wordlist=/usr/share/wordlists/rockyou.txt orestis_id_rsa_hash.txt ┌[siunam♥Mercury]-(~/ctf/CrewCTF-2023/Forensics/Encrypt10n)-[2023.07.08|21:20:10(HKT)] └> nano password.txt ┌[siunam♥Mercury]-(~/ctf/CrewCTF-2023/Forensics/Encrypt10n)-[2023.07.08|21:20:23(HKT)] └> john --wordl

### 2. Find the flag (command 2)

In this challenge, we can download a file: As you can see, the flag file is just some raw bytes. Based on the previous part, the flag file should be encrypted with TrueCrypt. So, we can use truecrypt2john to crack it: Can confirm the password is Strooooong_Passwword. To decrypt the file file, we can use cryptsetup. (All steps are from https://kenfavors.com/code/how-to-open-a-truecrypt-container-using-cryptsetup/) Open the encrypted file container: Note: The first flag is the encrypted flag file,

```bash
┌[siunam♥Mercury]-(~/ctf/CrewCTF-2023/Forensics/Encrypt10n)-[2023.07.08|21:31:31(HKT)]
└> sudo cryptsetup --type tcrypt open flag flag
Enter passphrase for flag:
```

**Expected:** ┌[siunam♥Mercury]-(~/ctf/CrewCTF-2023/Forensics/Encrypt10n)-[2023.07.08|21:20:00(HKT)] └> truecrypt2john flag > flag.truecrypt ┌[siunam♥Mercury]-(~/ctf/CrewCTF-2023/Forensics/Encrypt10n)-[2023.07.08|21:20:07(HKT)] └> john --wordlist=/usr/share/wordlists/rockyou.txt orestis_id_rsa_hash.txt ┌[siunam♥Mercury]-(~/ctf/CrewCTF-2023/Forensics/Encrypt10n)-[2023.07.08|21:20:10(HKT)] └> nano password.txt ┌[siunam♥Mercury]-(~/ctf/CrewCTF-2023/Forensics/Encrypt10n)-[2023.07.08|21:20:23(HKT)] └> john --wordl

### 3. Find the flag (command 3)

In this challenge, we can download a file: As you can see, the flag file is just some raw bytes. Based on the previous part, the flag file should be encrypted with TrueCrypt. So, we can use truecrypt2john to crack it: Can confirm the password is Strooooong_Passwword. To decrypt the file file, we can use cryptsetup. (All steps are from https://kenfavors.com/code/how-to-open-a-truecrypt-container-using-cryptsetup/) Open the encrypted file container: Note: The first flag is the encrypted flag file,

```bash
┌[siunam♥Mercury]-(~/ctf/CrewCTF-2023/Forensics/Encrypt10n)-[2023.07.08|21:37:26(HKT)]
└> mkdir /mnt/flag
```

**Expected:** ┌[siunam♥Mercury]-(~/ctf/CrewCTF-2023/Forensics/Encrypt10n)-[2023.07.08|21:20:00(HKT)] └> truecrypt2john flag > flag.truecrypt ┌[siunam♥Mercury]-(~/ctf/CrewCTF-2023/Forensics/Encrypt10n)-[2023.07.08|21:20:07(HKT)] └> john --wordlist=/usr/share/wordlists/rockyou.txt orestis_id_rsa_hash.txt ┌[siunam♥Mercury]-(~/ctf/CrewCTF-2023/Forensics/Encrypt10n)-[2023.07.08|21:20:10(HKT)] └> nano password.txt ┌[siunam♥Mercury]-(~/ctf/CrewCTF-2023/Forensics/Encrypt10n)-[2023.07.08|21:20:23(HKT)] └> john --wordl

## Placeholders to review

`HKT`, `DJQ7`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
