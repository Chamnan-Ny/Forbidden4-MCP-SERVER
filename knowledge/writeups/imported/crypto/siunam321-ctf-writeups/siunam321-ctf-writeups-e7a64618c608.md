# Xorathrust

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E263EF3127B60EDD`
> Repository: siunam321/CTF-Writeups
> Original path: KnightCTF-2023/Cryptography/Xorathrust/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/KnightCTF-2023/Cryptography/Xorathrust/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** KnightCTF 2023
**Difficulty:** 

## Description

Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆ Challenge static score: 25

## Concept

Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆ Challenge static score: 25

## Objective

Reproduce the documented solution for Xorathrust and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Backgrond
- Find the flag
- Find the flag (command 2)
- Find the flag (command 3)

## Tools

python, file

## Phases

### analysis: Backgrond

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

### flag_recovery: Find the flag

flag.enc.txt: encrypt.py: As you can see, the original flag.txt is being XOR'ed, and every characters of flag.txt is XOR'ed by hex 66. Armed with above information, we can reverse it by XOR'ing hex 66: Found the flag! Flag: <REDACTED_FLAG>

```bash
┌[root♥siunam]-(~/ctf/KnightCTF-2023/Cryptography/Xorathrust/Xorathrust)-[2023.01.21|18:24:46(HKT)]
└> xxd flag.enc.txt
00000000: 2d25 3220 1d0c 1353 1239 5239 0452 530f  -%2 ...S.9R9.RS.
00000010: 0539 1e56 141b                           .9.V..
```

### flag_recovery: Find the flag (command 2)

flag.enc.txt: encrypt.py: As you can see, the original flag.txt is being XOR'ed, and every characters of flag.txt is XOR'ed by hex 66. Armed with above information, we can reverse it by XOR'ing hex 66: Found the flag! Flag: <REDACTED_FLAG>

```py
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

### flag_recovery: Find the flag (command 3)

flag.enc.txt: encrypt.py: As you can see, the original flag.txt is being XOR'ed, and every characters of flag.txt is XOR'ed by hex 66. Armed with above information, we can reverse it by XOR'ing hex 66: Found the flag! Flag: <REDACTED_FLAG>

```py
#!/usr/bin/env python3

XORedflag = ''

with open('flag.enc.txt', 'rb') as file:
    flag = file.read()
    flag = list(flag)
    
    for character in flag:
        XORedflag += chr(character ^ 0x66)

print(XORedflag)
```

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `KnightCTF-2023/Cryptography/Xorathrust/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/KnightCTF-2023/Cryptography/Xorathrust/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
