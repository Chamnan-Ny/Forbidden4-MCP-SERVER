---
id: challenge-either-or-neither-nor-e02adc
name: Either or Neither nor
description: 100 Points / 271 Solves Overall difficulty for me (From 1-10 stars): ★★★☆☆☆☆☆☆☆
category: crypto
triggers: [either or neither nor, xor, ritsec ctf 2023, either, neither, nor]
tools: [python, file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: siunam321-ctf-writeups-001762ebe283
source_type: challenge
version: 1.0.0
level: technique
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
optional_tools: [dcode]
---
# Either or Neither nor

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-001762ebe283.json` (`TECH-E26629F5B57B5BE6`)
**Source validation:** `imported`

## When to use

- Either or Neither nor
- xor
- RITSEC CTF 2023

## Steps

### 1. Find the flag

In this challenge, we can download a file: It's a Python script: The flag is being XOR'ed! To reverse that process, we can XOR back the enc_flag. However, I wasn't able to reverse it... Maybe I need to brute force the key?? Hmm... Maybe my Python skill sucks. Let's Google "XOR brute force online": dCode always work for me. But first, we need to convert those enc_flag ASCII decimal to hex: Then, copy and paste that to XOR decoder: Next, choose "KNOWING THE KEY SIZE (IN BYTES)", and type 4. This i

```bash
┌[siunam♥earth]-(~/ctf/RITSEC-CTF-2023/Crypto/Either-or-Neither-nor)-[2023.04.01|21:54:34(HKT)]
└> file chal.py
chal.py: Python script, ASCII text executable
```

### 2. Find the flag (command 2)

In this challenge, we can download a file: It's a Python script: The flag is being XOR'ed! To reverse that process, we can XOR back the enc_flag. However, I wasn't able to reverse it... Maybe I need to brute force the key?? Hmm... Maybe my Python skill sucks. Let's Google "XOR brute force online": dCode always work for me. But first, we need to convert those enc_flag ASCII decimal to hex: Then, copy and paste that to XOR decoder: Next, choose "KNOWING THE KEY SIZE (IN BYTES)", and type 4. This i

```python
#! /usr/bin/env python

flag = "XXXXXXXXXXXXXXXXXXXXX"
enc_flag = [91,241,101,166,85,192,87,188,110,164,99,152,98,252,34,152,117,164,99,162,107]

key = [0, 0, 0, 0]
KEY_LEN = 4

# Encrypt the flag
for idx, c in enumerate(flag):
    enc_flag = ord(c) ^ key[idx % len(key)]
```

### 3. Find the flag (command 3)

In this challenge, we can download a file: It's a Python script: The flag is being XOR'ed! To reverse that process, we can XOR back the enc_flag. However, I wasn't able to reverse it... Maybe I need to brute force the key?? Hmm... Maybe my Python skill sucks. Let's Google "XOR brute force online": dCode always work for me. But first, we need to convert those enc_flag ASCII decimal to hex: Then, copy and paste that to XOR decoder: Next, choose "KNOWING THE KEY SIZE (IN BYTES)", and type 4. This i

```python
#!/usr/bin/env python3

def main():
    enc_flag = [91,241,101,166,85,192,87,188,110,164,99,152,98,252,34,152,117,164,99,162,107]
    hexedEnc_flag = '0x'
    
    for c in enc_flag:
        hexedEnc_flag += hex(c)[2:]
    print(hexedEnc_flag)

if __name__ == '__main__':
    main()
```

## Placeholders to review

`RITSEC`, `HKT`, `XXXXXXXXXXXXXXXXXXXXX`, `KEY_LEN`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
