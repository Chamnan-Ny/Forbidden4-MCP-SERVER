---
id: challenge-ansible-vault-secret-b988cd
name: ansible vault secret
description: First check the file encrypted with Ansible Vault. We can use ansible2john to generate the hash to make it crackable. Then crack this hash using John The Ripper or Hashcat. After cracking and retrieving the passwrod, we can use it to decrypt the file as below.
category: pwn
triggers: [ansible vault secret, general, unknown, ansible, vault, secret]
tools: [file, hashcat, john]
artifacts: [.yml, .txt]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-9bc922300d75
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# ansible vault secret

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-9bc922300d75.json` (`TECH-B3059FA5E03F253D`)
**Source validation:** `imported`

## When to use

- ansible vault secret
- general
- Unknown

## Steps

### 1. Decryption

First check the file encrypted with Ansible Vault. We can use ansible2john to generate the hash to make it crackable. Then crack this hash using John The Ripper or Hashcat. After cracking and retrieving the passwrod, we can use it to decrypt the file as below.

```bash
cat example.yml

# -- output --
$ANSIBLE_VAULT;1.1;AES256
62313365396662343061393464336163383764373764613633653634306231386433626436623361
6134333665353966363534333632666535333761666131620a663537646436643839616531643561
63396265333966386166373632626539326166353965363262633030333630313338646335303630
3438626666666137650a353638643435666633633964366338633066623234616432373231333331
6564
```

### 2. Decryption (command 2)

First check the file encrypted with Ansible Vault. We can use ansible2john to generate the hash to make it crackable. Then crack this hash using John The Ripper or Hashcat. After cracking and retrieving the passwrod, we can use it to decrypt the file as below.

```bash
ansible2john example.yml > hash.txt
```

### 3. Decryption (command 3)

First check the file encrypted with Ansible Vault. We can use ansible2john to generate the hash to make it crackable. Then crack this hash using John The Ripper or Hashcat. After cracking and retrieving the passwrod, we can use it to decrypt the file as below.

```bash
john --wordlist=wordlist.txt hash.txt
# or
hashcat -a 0 -m 16900 hash.txt wordlist.txt
```

## Placeholders to review

`ANSIBLE_VAULT`, `AES256`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
