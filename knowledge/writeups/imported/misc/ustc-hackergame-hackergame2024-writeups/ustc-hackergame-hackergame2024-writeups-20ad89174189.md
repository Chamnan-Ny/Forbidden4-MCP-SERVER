# chat2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1CB06E94C498E8A9`
> Repository: USTC-Hackergame/hackergame2024-writeups
> Original path: official/哈希三碰撞/chat2.md
> Source: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/official/哈希三碰撞/chat2.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

Below is the equivalent Python code for the decompiled C program: This Python script performs the same operations as the provided C code. Here's a brief explanation: It reads an initial hex-encoded input and computes its SHA256 hash. It then goes through 100 rounds where it reads four salts per round, performs checks, and updates the hash values. After the rounds, it checks certain conditions on the hashes. It opens and prints the contents of flag2. It reads a magic data input, computes its hash, and then processes 100 paths. Each path consists of multiple rounds where salts are read and hashes are computed. It checks for duplicate paths and hash mismatches. Finally, it opens and prints the

## Concept

Below is the equivalent Python code for the decompiled C program: This Python script performs the same operations as the provided C code. Here's a brief explanation: It reads an initial hex-encoded input and computes its SHA256 hash. It then goes through 100 rounds where it reads four salts per round, performs checks, and updates the hash values. After the rounds, it checks certain conditions on the hashes. It opens and prints the contents of flag2. It reads a magic data input, computes its hash, and then processes 100 paths. Each path consists of multiple rounds where salts are read and hashes are computed. It checks for duplicate paths and hash mismatches. Finally, it opens and prints the

## Objective

Reproduce the documented solution for chat2 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- User
- o1-preview

## Tools

python, file

## Phases

### analysis: User

请把这段反编译得到的程序写成等价的 Python 代码

```c
int __fastcall main(int argc, const char **argv, const char **envp)
{
  _QWORD *v4; // rcx
  __int64 v5; // rdx
  __int64 v6; // rdx
  _QWORD *v7; // rcx
  __int64 v8; // rdx
  __int64 v9; // rdx
  _QWORD *v10; // rcx
  __int64 v11; // rdx
  __int64 v12; // rdx
  int v13; // eax
  int i; // [rsp+0h] [rbp-30A0h]
  int v15; // [rsp+4h] [rbp-309Ch]
  int j; // [rsp+8h] [rbp-3098h]
  int k; // [rsp+Ch] [rbp-3094h]
  int v18; // [rsp+10h] [rbp-3090h]
  int m; // [rsp+14h] [rbp-308Ch]
  int v20; // [rsp+18h] [rbp-3088h]
  int ii; // [rsp+1Ch] [rbp-3084h]
  int c; // [rsp+20h] [rbp-3080h]
  int v23; // [rsp+24h] [rbp-307Ch]
  size_t v24; // [rsp+28h] [rbp-3078h] BYREF
  size_t n; // [rsp+30h] [rbp-3070h] BYREF
  size_t v26; // [rsp+38h] [rbp-3068h] BYREF
  size_t v27; // [rsp+40h] [rbp-3060h] BYREF
  size_t v28; // [rsp+48h] [rbp-3058h] BYREF
  FILE *stream; // [rsp+50h] [rbp-3050h]
  FILE *v30; // [rsp+58h] [rbp-3048h]
  __int64 v31; // [rsp+60h] [rbp-3040h]
  size_t v32; // [rsp+68h] [rbp-3038h]
  size_t v33; // [rsp+70h] [rbp-3030h]
  size_t v34; // [rsp+78h] [rbp-3028h]
  __int64 v35; // [rsp+80h] [rbp-3020h] BYREF
  __int64 v36; // [rsp+88h] [rbp-3018h]
  __int64 v37; // [rsp+90h] [rbp-3010h]
  __int64 v38; // [rsp+98h] [rbp-3008h] BYREF
  __int64 s1; // [rsp+A0h] [rbp-3000h] BYREF
  __int64 v40; // [rsp+A8h] [rbp-2FF8h]
  __int64 v41; // [rsp+B0h] [rbp-2FF0h]
  __int64 v42; // [rsp+B8h] [rbp-2FE8h] BYREF
  __int64 s2; // [rsp+C0h] [rbp-2FE0h] BYREF
  __int64 v44; // [rsp+C8h] [rbp-2FD8h]
  __int64 v45; // [rsp+D0h] [rbp-2FD0h]
  __int64 v46; // [rsp+D8h] [rbp-2FC8h] BYREF
  _QWORD v47[4]; // [rsp+E0h] [rbp-2FC0h] BYREF
  __int64 v48; // [rsp+100h] [rbp-2FA0h] BYREF
  __int64 v49; // [rsp+108h] [rbp-2F98h]
  __int64 v50; // [rsp+110h] [rbp-2F90h]
  __int64 v51; // [rsp+118h] [rbp-2F88h]
  _BYTE v52[1008]; // [rsp+120h] [rbp-2F80h] BYREF
  _BYTE src[1008]; // [rsp+510h] [rbp-2B90h] BYREF
  _BYTE v54[1008]; // [rsp+900h] [rbp-27A0h] BYREF
  char v55[944]; // [rsp+CF0h] [rbp-23B0h] BYREF
  char s[2016]; // [rsp+10E0h] [rbp-1FC0h] BYREF
  _BYTE dest[2016]; // [rsp+18C0h] [rbp-17E0h] BYREF
  _BYTE v58[2032]; // [rsp+20B0h] [rbp-FF0h] BYREF
  _BYTE v59[2040]; // [rsp+28A0h] [rbp-800h] BYREF
  unsigned __int64 v60; // [rsp+3098h] [rbp-8h]

  v60 = __readfsqword(0x28u);
  setvbuf(_bss_start, 0LL, 2, 0LL);
  setvbuf(stdout, 0LL, 2, 0LL);
  setvbuf(stderr, 0LL, 2, 0LL);
  printf("Initial data: ");
  if ( !fgets(s, 2002, _bss_start) )
  {
    fwrite("Invalid input\n", 1uLL, 0xEuLL, stderr);
    return 1;
  }
  trim_newline(s);
  if ( (unsigned int)hex_to_bin(s, (__int64)v52, &v24) )
    goto LABEL_47;
  SHA256(v52, v24, &v35);
  s1 = v35;
  v40 = v36;
  v41 = v37;
  v42 = v38;
  s2 = v35;
  v44 = v36;
  v45 = v37;
  v46 = v38;
  for ( i = 0; i <= 99; ++i )
  {
    printf("Round %d\n", i + 1);
    printf("Salt 1: ");
    if ( !fgets(s, 2002, _bss_start) )
      goto LABEL_47;
    trim_newline(s);
    if ( (unsigned int)hex_to_bin(s, (__int64)src, &n) )
      goto LABEL_47;
    printf("Salt 2: ");
    if ( !fgets(s, 2002, _bss_start) )
      goto LABEL_47;
    trim_newline(s);
    if ( (unsigned int)hex_to_bin(s, (__int64)v54, &v26) )
      goto LABEL_47;
    printf("Salt 3: ");
    if ( !fgets(s, 2002, _bss_start) )
      goto LABEL_47;
    trim_newline(s);
    if ( (unsigned int)hex_to_bin(s, (__int64)v55, &v27) )
      goto LABEL_47;
    printf("Salt 4: ");
    if ( !fgets(s, 2002, _bss_start) )
      goto LABEL_47;
    trim_newline(s);
    if ( (unsigned int)hex_to_bin(s, (__int64)v59, &v28) )
      goto LABEL_47;
    if ( n != v27 || v26 != v28 )
    {
      fwrite("Length should be equal\n", 1uLL, 0x17uLL, stderr);
      return 1;
    }
    v33 = n + v26 + 32;
    memcpy(dest, src, n);
    v4 = &dest[n];
    v5 = v40;
    *v4 = s1;
    v4[1] = v5;
    v6 = v42;
    v4[2] = v41;
    v4[3] = v6;
    memcpy(&dest[n + 32], v54, v26);
    SHA256(dest, v33, &s1);
    v34 = v27 + v28 + 32;
    memcpy(v58, v55, v27);
    v7 = &v58[v27];
    v8 = v44;
    *v7 = s2;
    v7[1] = v8;
    v9 = v46;
    v7[2] = v45;
    v7[3] = v9;
    memcpy(&v58[v27 + 32], v59, v28);
    SHA256(v58, v34, &s2);
    if ( !memcmp(&s1, &s2, 0x20uLL) )
    {
      fwrite("Hash should be different\n", 1uLL, 0x19uLL, stderr);
      return 1;
    }
  }
  if ( memcmp(&v42, &v46, 8uLL) || memcmp(&v42, &v38, 8uLL) )
  {
    puts("Wrong answer");
    return 1;
  }
  stream = fopen("flag2", "r");
  if ( !stream )
    goto LABEL_27;
  while ( 1 )
  {
    c = fgetc(stream);
    if ( c == -1 )
      break;
    putchar(c);
  }
  fclose(stream);
  printf("Magic data: ");
  if ( !fgets(s, 2002, _bss_start) || (trim_newline(s), (unsigned int)hex_to_bin(s, (__int64)src, &n)) )
  {
LABEL_47:
    fwrite("Invalid input\n", 1uLL, 0xEuLL, stderr);
    return 1;
  }
  SHA256(src, n, v47);
  v15 = 0;
  for ( j = 0; j <= 99; ++j )
  {
    printf("How many rounds for path %d: ", j + 1);
    if ( !fgets(s, 2002, _bss_start) )
      goto LABEL_47;
    trim_newline(s);
    v31
```

### analysis: o1-preview

Below is the equivalent Python code for the decompiled C program: This Python script performs the same operations as the provided C code. Here's a brief explanation: It reads an initial hex-encoded input and computes its SHA256 hash. It then goes through 100 rounds where it reads four salts per round, performs checks, and updates the hash values. After the rounds, it checks certain conditions on the hashes. It opens and prints the contents of flag2. It reads a magic data input, computes its hash

```python
import sys
import hashlib

def hex_to_bin(s):
    try:
        data = bytes.fromhex(s)
        return data
    except ValueError:
        return None

def read_salt(n):
    print("Salt %d: " % n, end='')
    s = sys.stdin.readline()
    if not s:
        print("Invalid input", file=sys.stderr)
        exit(1)
    s = s.strip('\n')
    data = hex_to_bin(s)
    if data is None:
        print("Invalid input", file=sys.stderr)
        exit(1)
    return data

def main():
    # Initial data
    print("Initial data: ", end='')
    s = sys.stdin.readline()
    if not s:
        print("Invalid input", file=sys.stderr)
        return 1
    s = s.strip('\n')
    data = hex_to_bin(s)
    if data is None:
        print("Invalid input", file=sys.stderr)
        return 1
    hash1 = hashlib.sha256(data).digest()
    hash_s1 = hash1
    hash_s2 = hash1

    # First loop of 100 rounds
    for i in range(100):
        print("Round %d" % (i+1))
        Salt1 = read_salt(1)
        Salt2 = read_salt(2)
        Salt3 = read_salt(3)
        Salt4 = read_salt(4)
        if len(Salt1) != len(Salt3) or len(Salt2) != len(Salt4):
            print("Length should be equal", file=sys.stderr)
            return 1
        data1 = Salt1 + hash_s1 + Salt2
        hash_s1 = hashlib.sha256(data1).digest()
        data2 = Salt3 + hash_s2 + Salt4
        hash_s2 = hashlib.sha256(data2).digest()
        if hash_s1 == hash_s2:
            print("Hash should be different", file=sys.stderr)
            return 1
    # After 100 rounds, check the last 8 bytes
    if hash_s1[24:32] != hash_s2[24:32] or hash_s1[24:32] != hash1[24:32]:
        print("Wrong answer")
        return 1
    # Open and print 'flag2'
    try:
        with open('flag2', 'r') as f:
            for line in f:
                print(line, end='')
    except FileNotFoundError:
        print("Can't open file", file=sys.stderr)
        return 1
    # Magic data
    print("Magic data: ", end='')
    s = sys.stdin.readline()
    if not s:
        print("Invalid input", file=sys.stderr)
        return 1
    s = s.strip('\n')
    data = hex_to_bin(s)
    if data is None:
        print("Invalid input", file=sys.stderr)
        return 1
    temp_hash = hashlib.sha256(data).digest()
    paths = []
    # Second loop of 100 paths
    for j in range(100):
        print("How many rounds for path %d: " % (j+1), end='')
        s = sys.stdin.readline()
        if not s:
            print("Invalid input", file=sys.stderr)
            return 1
        s = s.strip('\n')
        try:
            num_rounds = int(s)
            if num_rounds  100:
                raise ValueError
        except ValueError:
            print("Invalid number of rounds", file=sys.stderr)
            return 1
        path_salts = []
        temp_temp_hash = temp_hash
        for k in range(num_rounds):
            print("Round %d" % (k+1))
            Salt1 = read_salt(1)
            Salt2 = read_salt(2)
            path_salts.append( (Salt1, Salt2) )
            data = Salt1 + temp_temp_hash + Salt2
            temp_temp_hash = hashlib.sha256(data).digest()
        if temp_temp_hash != hash1:
            print("Hash does not match", file=sys.stderr)
            return 1
        # Check for duplicates
        duplicate = False
        for previous_path in paths:
            if len(previous_path) != len(path_salts):
                continue
            is_same = True
            for (prev_salt1, prev_salt2), (salt1, salt2) in zip(previous_path, path_salts):
                if prev_salt1 != salt1 or prev_salt2 != salt2:
                    is_same = False
                    break
            if is_same:
                duplicate = True
                break
        if duplicate:
            print("Duplicate path", file=sys.stderr)
            return 1
        paths.append(path_salts)
    # Open and print 'flag3'
    try:
        with open('flag3', 'r') as f:
            for line in f:
                print(line, end='')
    except FileNotFoundError:
        print("Can't open file", file=sys.stderr)
        return 1

if __name__ == '__main__':
    main()
```

## Source

- Repository: `USTC-Hackergame/hackergame2024-writeups`
- Path: `official/哈希三碰撞/chat2.md`
- Commit: `deb6fa3f906e2d0e905f5de5b12757d89f54f812`
- URL: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/official/哈希三碰撞/chat2.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
