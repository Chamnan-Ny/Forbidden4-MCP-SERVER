# Hero Ransom

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-81637EB37913B38A`
> Repository: HeroCTF/HeroCTF_v5
> Original path: Reverse/HeroRansom/README.md
> Source: https://github.com/HeroCTF/HeroCTF_v5/blob/2c5d2d263493f4c2ddc581f9eb4c5e8ac1ff4af0/Reverse/HeroRansom/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `obfuscation`
**Platform:** HeroCTF V 5
**Difficulty:** 

## Description

The mission of analyzing this malware is given to you in order to recover an encrypted file. Do not run the malware on yout host machine. Format : <REDACTED_FLAG> Authors : SoEasY & Log_s

## Concept

The mission of analyzing this malware is given to you in order to recover an encrypted file. Do not run the malware on yout host machine. Format : <REDACTED_FLAG> Authors : SoEasY & Log_s

## Objective

Reproduce the documented solution for Hero Ransom and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Packer
- Packer (command 2)
- Malware
- Malware (command 2)

## Tools

python, file, exiftool, pycryptodome

## Phases

### analysis: Packer

If we open the binary in IDA, we can se a lot of stuff going on in the main. One interesting thing is that at the end of the program, we have an interesting call: ((void (*)(void))(v7 + *(unsigned int *)(*(int *)(v7 + 60) + v7 + 40)))(); which is call rcx. Let's choose the quick win option and debug the main until this call. Let's see what's going on in those instructions: We can see that r14 the address of a PE in memory. Using the PE format documentation, we can see that [r14+3Ch] contain the

Documented artifact:
.text:0x140001BF8     movsxd  rax, dword ptr [r14+3Ch]
.text:0x140001BFC     mov     ecx, [rax+r14+28h]
.text:0x140001C01     add     rcx, r14
.text:0x140001C04     call    rcx

**Expected:** 117: object
  name: "[64] C:\\Users\\user\\Desktop\\HERO\\hero_ransom.exe"
  pid:        4284.     10BCh       10274o 0000000000000000000000000000000000000000000000000001000010111100b '�.......'
...
PS C:\Users\user\Desktop\HERO> .\hollows_hunter64.exe /pid 4284
HollowsHunter v.0.3.5 (x64)
Built on: Nov  6 2022

using: PE-sieve v.{target_ip}

>> Scanning PID: 4284 : hero_ransom.exe
>> Detected: 4284
--------
SUMMARY:
Scan at: 05/14/23 15:36:43 (1684071403)
Finished scan in: 32 milliseconds
[*] Total scanned: 1
[*] Total suspicious: 1
[+] List of suspicious:
[0]: PID: 4284, Name: hero_ransom.exe

### analysis: Packer (command 2)

If we open the binary in IDA, we can se a lot of stuff going on in the main. One interesting thing is that at the end of the program, we have an interesting call: ((void (*)(void))(v7 + *(unsigned int *)(*(int *)(v7 + 60) + v7 + 40)))(); which is call rcx. Let's choose the quick win option and debug the main until this call. Let's see what's going on in those instructions: We can see that r14 the address of a PE in memory. Using the PE format documentation, we can see that [r14+3Ch] contain the

```bash
PS C:\Users\user\Desktop\HERO> ls .\hollows_hunter.dumps\process_4284\

    Répertoire : C:\Users\user\Desktop\HERO\hollows_hunter.dumps\process_4284

Mode                 LastWriteTime         Length Name
----                 -------------         ------ ----
-a----        14/05/2023     15:36         516096 1cf23e40000.exe
-a----        14/05/2023     15:36            324 dump_report.json
-a----        14/05/2023     15:36            971 scan_report.json
```

**Expected:** 117: object
  name: "[64] C:\\Users\\user\\Desktop\\HERO\\hero_ransom.exe"
  pid:        4284.     10BCh       10274o 0000000000000000000000000000000000000000000000000001000010111100b '�.......'
...
PS C:\Users\user\Desktop\HERO> .\hollows_hunter64.exe /pid 4284
HollowsHunter v.0.3.5 (x64)
Built on: Nov  6 2022

using: PE-sieve v.{target_ip}

>> Scanning PID: 4284 : hero_ransom.exe
>> Detected: 4284
--------
SUMMARY:
Scan at: 05/14/23 15:36:43 (1684071403)
Finished scan in: 32 milliseconds
[*] Total scanned: 1
[*] Total suspicious: 1
[+] List of suspicious:
[0]: PID: 4284, Name: hero_ransom.exe

### analysis: Malware

Let's fire up IDA. We know that the malware encrypted the flag file. The string pannel mentions Cryptography and hashes. A search by string for "crypto" tells us that the used library is Crypto++. Let's take a look at the main function. Two functions are called. The first one takes 3 arguments. A pointer, a string ("."), and the length of the string (1). We can assume that this is the C++ string constructor, and that v4 now holds a string containing ".". This string is passed to the second funct

```c
int __cdecl main(int argc, const char **argv, const char **envp)
{
  __int128 v4; // [rsp+20h] [rbp-28h] BYREF
  __int64 v5; // [rsp+30h] [rbp-18h]
  __int64 v6; // [rsp+38h] [rbp-10h]

  v5 = 0i64;
  v6 = 0i64;
  v4 = 0i64;
  sub_7FF68449A950(&v4, ".", 1i64);
  sub_7FF684495740(&v4);
  return 0;
}
```

**Expected:** shows that the function returns a timestamp.

### analysis: Malware (command 2)

Let's fire up IDA. We know that the malware encrypted the flag file. The string pannel mentions Cryptography and hashes. A search by string for "crypto" tells us that the used library is Crypto++. Let's take a look at the main function. Two functions are called. The first one takes 3 arguments. A pointer, a string ("."), and the length of the string (1). We can assume that this is the C++ string constructor, and that v4 now holds a string containing ".". This string is passed to the second funct

```c
v19 = unknown_libname_39(0i64);
*(_WORD *)v18 = v16->m128i_i16[0] ^ v19;
v18[2] = v16->m128i_i8[2] ^ BYTE2(v19);
v18[3] = v16->m128i_i8[3] ^ HIBYTE(v19);
*((_WORD *)v18 + 2) = v16->m128i_i16[2] ^ v19;
v18[6] = v16->m128i_i8[6] ^ BYTE2(v19);
v18[7] = v16->m128i_i8[7] ^ HIBYTE(v19);
*((_WORD *)v18 + 4) = v16->m128i_i16[4] ^ v19;
v18[10] = v16->m128i_i8[10] ^ BYTE2(v19);
v18[11] = v16->m128i_i8[11] ^ HIBYTE(v19);
*((_WORD *)v18 + 6) = v16->m128i_i16[6] ^ v19;
v18[14] = v16->m128i_i8[14] ^ BYTE2(v19);
v18[15] = v16->m128i_i8[15] ^ HIBYTE(v19);
*((_WORD *)v18 + 8) = v16[1].m128i_i16[0] ^ v19;
v18[18] = v16[1].m128i_i8[2] ^ BYTE2(v19);
v18[19] = v16[1].m128i_i8[3] ^ HIBYTE(v19);
*((_WORD *)v18 + 10) = v16[1].m128i_i16[2] ^ v19;
v18[22] = v16[1].m128i_i8[6] ^ BYTE2(v19);
v18[23] = v16[1].m128i_i8[7] ^ HIBYTE(v19);
*((_WORD *)v18 + 12) = v16[1].m128i_i16[4] ^ v19;
v18[26] = v16[1].m128i_i8[10] ^ BYTE2(v19);
v18[27] = v16[1].m128i_i8[11] ^ HIBYTE(v19);
*((_WORD *)v18 + 14) = v16[1].m128i_i16[6] ^ v19;
v18[30] = v16[1].m128i_i8[14] ^ BYTE2(v19);
v18[31] = v16[1].m128i_i8[15] ^ HIBYTE(v19);
```

**Expected:** shows that the function returns a timestamp.

### analysis: Malware (command 3)

Let's fire up IDA. We know that the malware encrypted the flag file. The string pannel mentions Cryptography and hashes. A search by string for "crypto" tells us that the used library is Crypto++. Let's take a look at the main function. Two functions are called. The first one takes 3 arguments. A pointer, a string ("."), and the length of the string (1). We can assume that this is the C++ string constructor, and that v4 now holds a string containing ".". This string is passed to the second funct

```c
// Microsoft VisualC 64bit universal runtime
__int64 __fastcall unknown_libname_39(__int64 *a1)
{
  __int64 v2; // rdx
  struct _FILETIME SystemTimeAsFileTime; // [rsp+30h] [rbp+8h] BYREF

  SystemTimeAsFileTime = 0i64;
  GetSystemTimeAsFileTime(&SystemTimeAsFileTime);
  if ( *(_QWORD *)&SystemTimeAsFileTime - 116444736000000000i64 >= 325368000000000000i64 )
    v2 = -1i64;
  else
    v2 = (*(_QWORD *)&SystemTimeAsFileTime - 116444736000000000i64) / 10000000;
  if ( a1 )
    *a1 = v2;
  return v2;
}
```

**Expected:** shows that the function returns a timestamp.

## Source

- Repository: `HeroCTF/HeroCTF_v5`
- Path: `Reverse/HeroRansom/README.md`
- Commit: `2c5d2d263493f4c2ddc581f9eb4c5e8ac1ff4af0`
- URL: https://github.com/HeroCTF/HeroCTF_v5/blob/2c5d2d263493f4c2ddc581f9eb4c5e8ac1ff4af0/Reverse/HeroRansom/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
