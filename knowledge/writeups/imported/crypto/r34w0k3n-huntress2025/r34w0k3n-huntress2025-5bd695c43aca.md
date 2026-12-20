# 01 Trust Me

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-39ACBC41D8DC2C4C`
> Repository: r34w0k3n/huntress2025
> Original path: Challenges/Day 07/01 - Trust Me.md
> Source: https://github.com/r34w0k3n/huntress2025/blob/e8395f3ac8eff608ab82671ec61d68ab1e0e9867/Challenges/Day%2007/01%20-%20Trust%20Me.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Huntress 2025
**Difficulty:** 

## Description

Category: Miscellaneous Author: John Hammond The goal of this challenge was to get players to figure how to run a process as TrustedInsaller, but I found that kind of boring. I decided to turn this into a reverse engineering challenge instead. I began by exfiltrating C:\Users\Administrator\Desktop\TrustMe.exe over SMB and then opened it in IDA. The top half of the WinMain function looked like this: It read in a key.bin file and then allocated a buffer for some arbitrary string. Immediately below was a loop containing this: So the ciphertext was base64 encoded, which could also be seen in IDA: Following the ciphertext was presumably the IV and a filepath for the key. The pivotal question was could I access that key? Yes I could. After decoding and decryption, the flag got passed into a much larger function that seemed to create a special GUI window for viewing the flag, but reverse engine

## Concept

Category: Miscellaneous Author: John Hammond The goal of this challenge was to get players to figure how to run a process as TrustedInsaller, but I found that kind of boring. I decided to turn this into a reverse engineering challenge instead. I began by exfiltrating C:\Users\Administrator\Desktop\TrustMe.exe over SMB and then opened it in IDA. The top half of the WinMain function looked like this: It read in a key.bin file and then allocated a buffer for some arbitrary string. Immediately below was a loop containing this: So the ciphertext was base64 encoded, which could also be seen in IDA: Following the ciphertext was presumably the IV and a filepath for the key. The pivotal question was could I access that key? Yes I could. After decoding and decryption, the flag got passed into a much larger function that seemed to create a special GUI window for viewing the flag, but reverse engine

## Objective

Reproduce the documented solution for 01 Trust Me and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, file, john, pycryptodome

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```c
Sid = 0i64;
  if ( !ConvertStringSidToSidA(StringSid, &Sid) )
  {
    MessageBoxA(0i64, "Internal error: SID conversion failed.", "Error", 0x10u);
    return 2;
  }
  IsMember = 0;
  if ( !CheckTokenMembership(0i64, Sid, &IsMember) )
  {
    LocalFree(Sid);
    MessageBoxA(0i64, "Internal error: token check failed.", "Error", 0x10u);
    return 3;
  }
  if ( !IsMember )
  {
    LocalFree(Sid);
    MessageBoxA(
      0i64,
      "I don't trust ya! I'll give you the flag... but only if you have Trusted Installer permissions!",
      "Access denied",
      0x30u);
    return 1;
  }
  v5 = fopen(off_14001D008, "rb");
  v6 = v5;
  if ( !v5 )
  {
    LocalFree(Sid);
    MessageBoxA(0i64, "Could not open key.bin. Are permissions set for TrustedInstaller only?", "Key error", 0x10u);
    return 4;
  }
  v7 = fread(Buffer, 1ui64, 0x20ui64, v5);
  fclose(v6);
  if ( v7 != 32 )
  {
    LocalFree(Sid);
    MessageBoxA(0i64, "key.bin must be exactly 32 bytes (AES-256 key).", "Key error", 0x10u);
    return 5;
  }
  v8 = 0i64;
  v9 = ::Str;
  v10 = strlen(::Str);
  v11 = j__malloc_base(3 * ((v10 >> 2) + 1));
  if ( !v11 )
  {
    v11 = 0i64;
    goto LABEL_34;
  }
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```c
LABEL_34:
  if ( (v8 & 0xF) != 0 )
  {
    wsprintfA(v29, "Cipher length %u is not a multiple of 16.\nBase64 likely corrupted.", v8);
    v19 = "Bad ciphertext";
    v20 = v29;
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```c
.rdata:0000000140012480 aWx6eetgxddnmct db 'Wx6eETGXddnmCT4qZ7BxgRYpC+kdjjFzXxW+BM4HiI3GPaslpFBnpk9XplnaSxNg',0
.rdata:0000000140012480                                         ; DATA XREF: .data:Str↓o
.rdata:00000001400124C1                 align 8
.rdata:00000001400124C8 unk_1400124C8   db    4                 ; DATA XREF: WinMain+2EA↑o
.rdata:00000001400124C9                 db 0C9h
.rdata:00000001400124CA                 db 0E6h
.rdata:00000001400124CB                 db  53h ; S
.rdata:00000001400124CC                 db  65h ; e
.rdata:00000001400124CD                 db  56h ; V
.rdata:00000001400124CE                 db  8Dh
.rdata:00000001400124CF                 db  0Fh
.rdata:00000001400124D0                 db  8Ah
.rdata:00000001400124D1                 db    2
.rdata:00000001400124D2                 db 0F5h
.rdata:00000001400124D3                 db  26h ; &
.rdata:00000001400124D4                 db 0BAh
.rdata:00000001400124D5                 db    0
.rdata:00000001400124D6                 db 0FCh
.rdata:00000001400124D7                 db  5Bh ; [
.rdata:00000001400124D8 aCCtfKeyBin     db 'C:\\ctf\\key.bin',0 ; DATA XREF: .data:off_14001D008↓o
.rdata:00000001400124E9                 align 10h
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```python
#!/usr/bin/env python3
import base64
from Crypto.Cipher import AES
from Crypto.Util.Padding import unpad

def main():
    flag = base64.b64decode(b"Wx6eETGXddnmCT4qZ7BxgRYpC+kdjjFzXxW+BM4HiI3GPaslpFBnpk9XplnaSxNg")
    iv = b"\x04\xC9\xE6\x53\x65\x56\x8D\x0F\x8A\x02\xF5\x26\xBA\x00\xFC\x5B"
    key = base64.b64decode(b"xck724QVNPrlVF7csPEgQdEM1NkO4Wp9gjX6ZXyTgl0=")

    cipher = AES.new(key, AES.MODE_CBC, iv=iv)
    
    print(unpad(cipher.decrypt(flag), AES.block_size).decode().strip())
   
if __name__ == "__main__":
    main()
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```bash
python solve.py
<REDACTED_FLAG>
```

## Source

- Repository: `r34w0k3n/huntress2025`
- Path: `Challenges/Day 07/01 - Trust Me.md`
- Commit: `e8395f3ac8eff608ab82671ec61d68ab1e0e9867`
- URL: https://github.com/r34w0k3n/huntress2025/blob/e8395f3ac8eff608ab82671ec61d68ab1e0e9867/Challenges/Day%2007/01%20-%20Trust%20Me.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
