# The Payload

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-76CD5FCCE141F074`
> Repository: CleanCoderK/Holmes_CTF_2025_HTB
> Original path: 04_The_Payload.md
> Source: https://github.com/CleanCoderK/Holmes_CTF_2025_HTB/blob/f8d8b623a8196e71e60ec1bce02cc42c59877a94/04_The_Payload.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Holmes CTF 2025 HTB
**Difficulty:** 

## Description

Q01) During execution, the malware initializes the COM library on its main thread. Based on the imported functions, which DLL is responsible for providing this functionality? (filename.ext) We checked the COM library from this site. To use basic COM services, all COM threads of execution in clients and out-of-process servers must call either the CoInitialize or CoInitializeEx function before calling any other COM function, except memory allocation calls. Based on this, we searched for CoInitialize in Ghidra’s Symbol Tree and found that ole32.dll is responsible.

## Concept

Q01) During execution, the malware initializes the COM library on its main thread. Based on the imported functions, which DLL is responsible for providing this functionality? (filename.ext) We checked the COM library from this site. To use basic COM services, all COM threads of execution in clients and out-of-process servers must call either the CoInitialize or CoInitializeEx function before calling any other COM function, except memory allocation calls. Based on this, we searched for CoInitialize in Ghidra’s Symbol Tree and found that ole32.dll is responsible.

## Objective

Reproduce the documented solution for The Payload and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Q02
- Q05
- Q05 (command 2)
- Q10

## Tools

python, file, ghidra, docker

## Phases

### analysis: Q02

Q02) Which GUID is used by the binary to instantiate the object containing the data and code for execution? (----) The binary calls CoCreateInstance(...) to instantiate a COM object. The first parameter is the CLSID (Class ID) of the COM object to be created in which the GUID used to instantiate the object is dabcd999-1234-4567-89ab-1234567890ff.

Documented artifact:
HVar8 = CoCreateInstance(
    (IID *)&_GUID_dabcd999_1234_4567_89ab_1234567890ff,
    (LPUNKNOWN)0x0,
    0x17,
    (IID *)&_GUID_00000000_0000_0000_c000_000000000046,
    ppv
);

if (HVar8 lpVtbl->QueryInterface)(
                    local_228,
                    (IID *)&_GUID_4ea3dc6b_80e0_37c0_9953_117d0dcb9451,
                    &local_208
                );
    }
    (*local_228->lpVtbl->Release)(local_228);
    if (HVar8 < 0) goto LAB_140001ced;
}

### analysis: Q05

Q05) Identify the multiplication and addition constants used by the binary's key generation algorithm for decryption. (*, h) While analyzing the binary in Ghidra, we inspected the main function and located an arithmetic operation at line 95 of the decompiler output: Switching to the disassembly view confirmed our findings. At LAB_140001f00, the corresponding instructions were:

Documented artifact:
local_1f8._Buf[(longlong)pIVar12] = (char)pIVar12 * '\a' + 'B';

**Expected:** output: Switching to the disassembly view confirmed our findings.

### analysis: Q05 (command 2)

Q05) Identify the multiplication and addition constants used by the binary's key generation algorithm for decryption. (*, h) While analyzing the binary in Ghidra, we inspected the main function and located an arithmetic operation at line 95 of the decompiler output: Switching to the disassembly view confirmed our findings. At LAB_140001f00, the corresponding instructions were:

Documented artifact:
LAB_140001f00                                   XREF[2]:     140001d75(j), 140001f17(j)  
       140001f00 0f b6 c2        MOVZX      EAX,_Argv
       140001f03 6b c8 07        IMUL       _Argc,EAX,0x7
       140001f06 80 c1 42        ADD        _Argc,0x42

**Expected:** output: Switching to the disassembly view confirmed our findings.

### analysis: Q10

Q10) Find → Block → Flag: Identify the killswitch domain, spawn the Docker to block it, and claim the flag. (<REDACTED_FLAG>"KXgmYHMADxsV8uHiuPPB3w==" being prepared as an argument for the decryption routine. I used a Python command to decode this string, which resulted in a series of non-printable bytes: b')x&s\x00\x0f\x1b\x15\xf2\xe1\xe2\xb8\xf3\xc1\xdf'. Using the key generation algorithm ((i * 7 + 0x42)) identified in Q5,

```python
#!/usr/bin/env python3
# decrypt.py
# Decode a small Base64 blob and XOR with generated key:
# key[i] = (i * 7 + 0x42) & 0xFF (generate 32 bytes)

import base64

# hardcoded Base64 string observed in the binary
b64 = "KXgmYHMADxsV8uHiuPPB3w=="

# decode
data = base64.b64decode(b64)
print("Base64 decoded bytes:", data)
print("Decoded length:", len(data))

# generate 32-byte key using formula key[i] = (i*7 + 0x42) & 0xff
key = bytes(((i * 7 + 0x42) & 0xFF) for i in range(32))
print("Generated 32-byte key (hex):", key.hex())

# XOR decoded bytes with key (use first len(data) bytes of key)
decrypted = bytes(data[i] ^ key[i] for i in range(len(data)))

# print results
print("Decrypted bytes:", decrypted)
try:
    text = decrypted.decode('utf-8')
    print("Decrypted (utf-8):", text)
except UnicodeDecodeError:
    print("Decrypted data is not valid UTF-8; showing hex:")
    print(decrypted.hex())
```

### analysis: Q10 (command 2)

Q10) Find → Block → Flag: Identify the killswitch domain, spawn the Docker to block it, and claim the flag. (<REDACTED_FLAG>"KXgmYHMADxsV8uHiuPPB3w==" being prepared as an argument for the decryption routine. I used a Python command to decode this string, which resulted in a series of non-printable bytes: b')x&s\x00\x0f\x1b\x15\xf2\xe1\xe2\xb8\xf3\xc1\xdf'. Using the key generation algorithm ((i * 7 + 0x42)) identified in Q5,

```bash
python decrypt.py
Base64 decoded bytes: b')x&`s\x00\x0f\x1b\x15\xf2\xe1\xe2\xb8\xf3\xc1\xdf'
Decoded length: 16
Generated 32-byte key (hex): 424950575e656c737a81888f969da4abb2b9c0c7ced5dce3eaf1f8ff060d141b
Decrypted bytes: b'k1v7-echosim.net'
Decrypted (utf-8): k1v7-echosim.net
```

## Source

- Repository: `CleanCoderK/Holmes_CTF_2025_HTB`
- Path: `04_The_Payload.md`
- Commit: `f8d8b623a8196e71e60ec1bce02cc42c59877a94`
- URL: https://github.com/CleanCoderK/Holmes_CTF_2025_HTB/blob/f8d8b623a8196e71e60ec1bce02cc42c59877a94/04_The_Payload.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
