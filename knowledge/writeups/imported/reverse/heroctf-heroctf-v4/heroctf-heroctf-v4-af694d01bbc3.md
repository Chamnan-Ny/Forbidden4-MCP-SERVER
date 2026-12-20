# Resolver

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2117F31C094EBCCC`
> Repository: HeroCTF/HeroCTF_v4
> Original path: Reverse/Resolver/README.md
> Source: https://github.com/HeroCTF/HeroCTF_v4/blob/33057ed37e9c119c4ac9f949c9c14c451e46af4c/Reverse/Resolver/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** HeroCTF V 4
**Difficulty:** 

## Description

You are trying to get into a malware development forum and an administrator gives you this challenge to solve to get in. According to him, this function is used for dynamic resolving. He wants you to give him the values to pass as parameters to resolve the following functions: GetDateFormatWWorker (val1) IsWow64GuestMachineSupported (val2) SetThreadPreferredUILanguages (val3) Format : <REDACTED_FLAG> Author : SoEasY

## Concept

You are trying to get into a malware development forum and an administrator gives you this challenge to solve to get in. According to him, this function is used for dynamic resolving. He wants you to give him the values to pass as parameters to resolve the following functions: GetDateFormatWWorker (val1) IsWow64GuestMachineSupported (val2) SetThreadPreferredUILanguages (val3) Format : <REDACTED_FLAG> Author : SoEasY

## Objective

Reproduce the documented solution for Resolver and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write up
- Write up (command 2)

## Tools

python

## Phases

### analysis: Write up

This challenge is inspired by a Buer Loader malware sample that I've reversed some time ago. You can find it here: https://bazaar.abuse.ch/sample/ae3ac27e8303519cf04a053a424a0939ecc3905a9a62f33bae3a29f069251b1f/. Secondly, you'll have to find some ressources on Windows internal structures (TEB, PEB, ...) and PE format. I personally user those: https://www.aldeid.com/wiki/TEB-Thread-Environment-Block https://www.aldeid.com/wiki/PE-Portable-executable With all of this, we can create an annoted ver

```py
def ROR(x, n, bits=32):
    mask = (2**n) - 1
    mask_bits = x & mask
    return (x >> n) | (mask_bits << (bits - n))

def ROL(x, n, bits=32):
    return ROR(x, bits - n, bits)

def compute_checksum(function_name):
    sum = 0
    for c in function_name:
        c = ord(c)
        sum = ROL(sum, 0xE)
        if c < 0x61:
           sum += c
        else:
            sum += (c - 0x20)
    return sum

def main():
    result = {}
    export_table = open('kernel32_exports.txt', 'r')

    for line in export_table:
        function = line.split()[0]
        if function in ["GetDateFormatWWorker", "IsWow64GuestMachineSupported", "SetThreadPreferredUILanguages"]:
            hash = hex(compute_checksum(function))
            result[function] = hash
    export_table.close()
    
    print(f"[+] Result: {result}")
    print("[+] Flag: Hero{" + f"{result['GetDateFormatWWorker']}:{result['IsWow64GuestMachineSupported']}:{result['SetThreadPreferredUILanguages']}" + "}")

if __name__ == '__main__':
    main()
```

### analysis: Write up (command 2)

This challenge is inspired by a Buer Loader malware sample that I've reversed some time ago. You can find it here: https://bazaar.abuse.ch/sample/ae3ac27e8303519cf04a053a424a0939ecc3905a9a62f33bae3a29f069251b1f/. Secondly, you'll have to find some ressources on Windows internal structures (TEB, PEB, ...) and PE format. I personally user those: https://www.aldeid.com/wiki/TEB-Thread-Environment-Block https://www.aldeid.com/wiki/PE-Portable-executable With all of this, we can create an annoted ver

```bash
python3 solve.py
[+] Result: {'GetDateFormatWWorker': '0xe3232703', 'IsWow64GuestMachineSupported': '0x89291c8b', 'SetThreadPreferredUILanguages': '0xac881638'}
[+] Flag: <REDACTED_FLAG>
```

## Source

- Repository: `HeroCTF/HeroCTF_v4`
- Path: `Reverse/Resolver/README.md`
- Commit: `33057ed37e9c119c4ac9f949c9c14c451e46af4c`
- URL: https://github.com/HeroCTF/HeroCTF_v4/blob/33057ed37e9c119c4ac9f949c9c14c451e46af4c/Reverse/Resolver/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
