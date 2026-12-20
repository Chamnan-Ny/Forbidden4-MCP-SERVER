# Either or Neither nor

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E26629F5B57B5BE6`
> Repository: siunam321/CTF-Writeups
> Original path: RITSEC-CTF-2023/Crypto/Either-or-Neither-nor/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/RITSEC-CTF-2023/Crypto/Either-or-Neither-nor/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** RITSEC CTF 2023
**Difficulty:** 

## Description

100 Points / 271 Solves Overall difficulty for me (From 1-10 stars): ★★★☆☆☆☆☆☆☆

## Concept

100 Points / 271 Solves Overall difficulty for me (From 1-10 stars): ★★★☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Either or Neither nor and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Find the flag
- Find the flag (command 2)
- Find the flag (command 3)

## Tools

python, file, dcode

## Phases

### flag_recovery: Find the flag

In this challenge, we can download a file: It's a Python script: The flag is being XOR'ed! To reverse that process, we can XOR back the enc_flag. However, I wasn't able to reverse it... Maybe I need to brute force the key?? Hmm... Maybe my Python skill sucks. Let's Google "XOR brute force online": dCode always work for me. But first, we need to convert those enc_flag ASCII decimal to hex: Then, copy and paste that to XOR decoder: Next, choose "KNOWING THE KEY SIZE (IN BYTES)", and type 4. This i

```bash
┌[siunam♥earth]-(~/ctf/RITSEC-CTF-2023/Crypto/Either-or-Neither-nor)-[2023.04.01|21:54:34(HKT)]
└> file chal.py
chal.py: Python script, ASCII text executable
```

### flag_recovery: Find the flag (command 2)

In this challenge, we can download a file: It's a Python script: The flag is being XOR'ed! To reverse that process, we can XOR back the enc_flag. However, I wasn't able to reverse it... Maybe I need to brute force the key?? Hmm... Maybe my Python skill sucks. Let's Google "XOR brute force online": dCode always work for me. But first, we need to convert those enc_flag ASCII decimal to hex: Then, copy and paste that to XOR decoder: Next, choose "KNOWING THE KEY SIZE (IN BYTES)", and type 4. This i

```py
#! /usr/bin/env python

flag = "XXXXXXXXXXXXXXXXXXXXX"
enc_flag = [91,241,101,166,85,192,87,188,110,164,99,152,98,252,34,152,117,164,99,162,107]

key = [0, 0, 0, 0]
KEY_LEN = 4

# Encrypt the flag
for idx, c in enumerate(flag):
    enc_flag = ord(c) ^ key[idx % len(key)]
```

### flag_recovery: Find the flag (command 3)

In this challenge, we can download a file: It's a Python script: The flag is being XOR'ed! To reverse that process, we can XOR back the enc_flag. However, I wasn't able to reverse it... Maybe I need to brute force the key?? Hmm... Maybe my Python skill sucks. Let's Google "XOR brute force online": dCode always work for me. But first, we need to convert those enc_flag ASCII decimal to hex: Then, copy and paste that to XOR decoder: Next, choose "KNOWING THE KEY SIZE (IN BYTES)", and type 4. This i

```py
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

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `RITSEC-CTF-2023/Crypto/Either-or-Neither-nor/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/RITSEC-CTF-2023/Crypto/Either-or-Neither-nor/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
