---
id: challenge-xorathrust-1c5561
name: Xorathrust
description: Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆ Challenge static score: 25
category: crypto
triggers: [xorathrust, xor, knightctf 2023]
tools: [python, file]
artifacts: [.txt, .zip]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-e7a64618c608
source_type: challenge
version: 1.0.0
level: technique
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Xorathrust

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-e7a64618c608.json` (`TECH-E263EF3127B60EDD`)
**Source validation:** `imported`

## When to use

- Xorathrust
- xor
- KnightCTF 2023

## Steps

### 1. Backgrond

In the challenge's description, we can download an attachment. Let's download it:

```bash
┌[root♥siunam]-(~/ctf/KnightCTF-2023/Cryptography/Xorathrust)-[2023.01.21|18:21:12(HKT)]
└> mv /home/nam/Downloads/Xorathrust-20230121T102216Z-001.zip .
┌[root♥siunam]-(~/ctf/KnightCTF-2023/Cryptography/Xorathrust)-[2023.01.21|18:22:29(HKT)]
└> unzip Xorathrust-20230121T102216Z-001.zip
Archive:  Xorathrust-20230121T102216Z-001.zip
  inflating: Xorathrust/flag.enc.txt
  inflating: Xorathrust/encrypt.py
┌[root♥siunam]-(~/ctf/KnightCTF-2023/Cryptography/Xorathrust)-[2023.01.21|18:22:40(HKT)]
└> cd Xorathrust
```

### 2. Find the flag

flag.enc.txt: encrypt.py: As you can see, the original flag.txt is being XOR'ed, and every characters of flag.txt is XOR'ed by hex 66. Armed with above information, we can reverse it by XOR'ing hex 66: Found the flag! Flag: <REDACTED_FLAG>

```bash
┌[root♥siunam]-(~/ctf/KnightCTF-2023/Cryptography/Xorathrust/Xorathrust)-[2023.01.21|18:24:46(HKT)]
└> xxd flag.enc.txt
00000000: 2d25 3220 1d0c 1353 1239 5239 0452 530f  -%2 ...S.9R9.RS.
00000010: 0539 1e56 141b                           .9.V..
```

### 3. Find the flag (command 2)

flag.enc.txt: encrypt.py: As you can see, the original flag.txt is being XOR'ed, and every characters of flag.txt is XOR'ed by hex 66. Armed with above information, we can reverse it by XOR'ing hex 66: Found the flag! Flag: <REDACTED_FLAG>

```python
def main():

    flag_enc = ""

    with open("flag.txt", "r") as infile:
        flag = infile.read()
        flag = list(flag)

        for each in flag:
            each = chr(ord(each) ^ 0x66)
            flag_enc += each

    with open("flag.enc", "w") as outfile:
        outfile.write(flag_enc)

if __name__ == "__main__":
    main()
```

### 4. Find the flag (command 3)

flag.enc.txt: encrypt.py: As you can see, the original flag.txt is being XOR'ed, and every characters of flag.txt is XOR'ed by hex 66. Armed with above information, we can reverse it by XOR'ing hex 66: Found the flag! Flag: <REDACTED_FLAG>

```python
#!/usr/bin/env python3

XORedflag = ''

with open('flag.enc.txt', 'rb') as file:
    flag = file.read()
    flag = list(flag)
    
    for character in flag:
        XORedflag += chr(character ^ 0x66)

print(XORedflag)
```

## Placeholders to review

`HKT`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
