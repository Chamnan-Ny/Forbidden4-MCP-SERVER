# Synopsis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3E978DDB3ABA8A1F`
> Repository: hackthebox/business-ctf-2025
> Original path: crypto/Curveware/README.md
> Source: https://github.com/hackthebox/business-ctf-2025/blob/2fe100549cd0f344d2fd4bb055fb4df0679aecec/crypto/Curveware/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Business CTF 2025
**Difficulty:** 

## Description

Curveware ​ 20th April 2025 ​ Prepared By: rasti ​ Challenge Author(s): rasti ​ Difficulty: Hard ​ Classification: Official

## Concept

This is where it should click for more experienced players: The plaintext hash is used as the nonce to sign the data and some of its bits are also appended in the file extension.* In other words, probably due to lack of cryptology knowledge, the ransomware authors made their ransomware useless. We know that leaking a few bits of the nonce does almost always guarantee that the private key can be recovered with lattice reduction techniques. Of course, this assumes that we have access to several samples which in our case are $18$ in total. The total leakage of each nonce (in bits) is: $$5 \cdot 8 = 40\ \<REDACTED_FLAG>$$ out of the total $256$ bits; that is $\sim 15\%$​ of the total bits. First, let

## Objective

Reproduce the documented solution for Synopsis and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Basic knowledge of decompilation
- Basic knowledge of how to use decompilation tools such as IDA, Binary Ninja, Ghidra etc
- Good C source code auditing
- Source code auditing of open source cryptographic libraries
- Good knowledge of elliptic curve-based signature schemes
- Good knowledge of how ECDSA and its variants work
- Familiar with SageMath

## Tools

python, file, ghidra, git, pycryptodome, sage

## Phases

### exploitation: Analyzing the source code

For this writeup, we will use the open source tool Ghidra. We will analyze the source code in chunks. Let us first jump to the main function which begins with the following: [GetUserNameA][2] is a function from the Windows library advapi32.dll. The MSDN docs are extremely useful and we will use them as our core documentation resource. Retrieves the name of the user associated with the current thread. The username is then checked with the hardcoded username htb_fhjxjxjaxkx and if it does not matc

```c
local_bcc = 0x80;
GetUserNameA(local_ba8,&local_bcc);
iVar1 = strcmp(local_ba8,"htb_fhjxjxjaxkx");
if (iVar1 == 0) {
		GetCurveParameters((undefined1 *)local_9e8);
  	... REDACTED ...
}
exit(1);
```

### exploitation: Analyzing the source code (command 2)

For this writeup, we will use the open source tool Ghidra. We will analyze the source code in chunks. Let us first jump to the main function which begins with the following: [GetUserNameA][2] is a function from the Windows library advapi32.dll. The MSDN docs are extremely useful and we will use them as our core documentation resource. Retrieves the name of the user associated with the current thread. The username is then checked with the hardcoded username htb_fhjxjxjaxkx and if it does not matc

```c
void GetCurveParameters(undefined1 *param_1)
{
  int iVar1;
  undefined8 uVar2;
  longlong *local_10;
  
  uVar2 = ec_get_curve_params_by_type(4,&local_10);
  if (((int)uVar2 == 0) && (local_10 != (longlong *)0x0)) {
    iVar1 = import_params(param_1,local_10);
    if (iVar1 == 0) {
      return;
    }
    exit(2);
  }
  exit(1);
}
```

### exploitation: Analyzing the source code (command 3)

For this writeup, we will use the open source tool Ghidra. We will analyze the source code in chunks. Let us first jump to the main function which begins with the following: [GetUserNameA][2] is a function from the Windows library advapi32.dll. The MSDN docs are extremely useful and we will use them as our core documentation resource. Retrieves the name of the user associated with the current thread. The username is then checked with the hardcoded username htb_fhjxjxjaxkx and if it does not matc

```c
undefined8 ec_get_curve_params_by_type(int param_1, undefined8 *param_2)
{
  undefined8 uVar1;
  uint local_c;
  
  if ((param_1 == 4) && (param_2 != (undefined8 *)0x0)) {
    uVar1 = local_strlen("SECP256R1",&local_c);
    if ((int)uVar1 == 0) {
      if (local_c != 9) {
        return 0xffffffff;
      }
      *param_2 = &secp256r1_str_params;
    }
    return uVar1;
  }
  return 0xffffffff;
}
```

### analysis: Getting the curve parameters

The first argument of ec_get_curve_params_by_type is the value 4. By looking at github, the first parameter's type if a custom-defined enum, namely ec_curve_type. With the help of GitHub search we follow the enum name and end up in lib_ecc_types.h [where][4] we see that the value 4 actually corresponds to the curve SECP256R1. What is left is research online for the parameters of this curve. [neuromancer.sk][5] is usually a good website that contains this type of information. Let us fire up a Sag

```python
sage: p = 0xffffffff00000001000000000000000000000000ffffffffffffffffffffffff
sage: K = GF(p)
sage: a = K(0xffffffff00000001000000000000000000000000fffffffffffffffffffffffc)
sage: b = K(0x5ac635d8aa3a93e7b3ebbd55769886bc651d06b0cc53b0f63bce3c3e27d2604b)
sage: E = EllipticCurve(K, (a, b))
sage: G = E(0x6b17d1f2e12c4247f8bce6e563a440f277037d812deb33a0f4a13945d898c296, 0x4fe342e2fe1a7f9b8ee7eb4a7c0f9e162bce33576b315ececbb6406837bf51f5)
sage: q = 0xffffffff00000000ffffffffffffffffbce6faada7179e84f3b9cac2fc632551
sage: E.set_order(q)
```

**Expected:** we see that the value 4 actually corresponds to the curve SECP256R1.

### analysis: Getting the curve parameters (command 2)

The first argument of ec_get_curve_params_by_type is the value 4. By looking at github, the first parameter's type if a custom-defined enum, namely ec_curve_type. With the help of GitHub search we follow the enum name and end up in lib_ecc_types.h [where][4] we see that the value 4 actually corresponds to the curve SECP256R1. What is left is research online for the parameters of this curve. [neuromancer.sk][5] is usually a good website that contains this type of information. Let us fire up a Sag

```c
get_random(local_bc8,0x20);
```

**Expected:** we see that the value 4 actually corresponds to the curve SECP256R1.

### analysis: Analyzing the ransomware main

The core logic of the ransomware is the following: The ransomware does the following: 1. It iterates through the entire user's profile directory. 2. It skips all files that are not directories. We understand this from the dwFileAttributes field of the FindFileData structure. This field is a dword that works as a multi-flag. The constants for these flags are found in the MSDN [docs][7]. The flag 0x10 corresponds to the FILE_ATTRIBUTE_DIRECTORY value and if it is set, this indicates that the curre

```c
pcVar3 = getenv("USERPROFILE");
_Count = strlen(pcVar3);
_Dest = (char *)calloc(_Count + 2,1);
_Str1 = local_b28.cFileName;
strncpy(_Dest,pcVar3,_Count);
sVar4 = strlen(_Dest);
pcVar3 = _Dest + sVar4;
pcVar3[0] = '\\';
pcVar3[1] = '*';
pcVar3[2] = '\0';
hFindFile = FindFirstFileA(_Dest,&local_b28);
do {
    iVar1 = strcmp(_Str1,".");
    if (iVar1 != 0) {
        iVar1 = strcmp(_Str1,"..");
        if ((iVar1 != 0) && (((byte)local_b28.dwFileAttributes & 0x10) != 0)) {
            _Count_00 = strlen(_Str1);
            sVar4 = _Count + _Count_00 + 1;
            pcVar3 = (char *)calloc(_Count + _Count_00 + 2,1);
            strncat(pcVar3,_Dest,_Count);
            sVar5 = strlen(pcVar3);
            (pcVar3 + sVar5)[0] = '\\';
            (pcVar3 + sVar5)[1] = '\0';
            strncat(pcVar3 + _Count + 1,_Str1,_Count_00);
            uVar6 = is_repository(pcVar3,sVar4);
            if ((char)uVar6 != '\0') {
                puVar8 = local_9e8;
                puVar9 = local_1578;
                for (lVar7 = 0x134; lVar7 != 0; lVar7 = lVar7 + -1) {
                    *puVar9 = *puVar8;
                    puVar8 = puVar8 + 1;
                    puVar9 = puVar9 + 1;
                }
                process_directory(pcVar3,sVar4,local_bc8,local_1578);
            }
            free(pcVar3);
        }
    }
		BVar2 = FindNextFileA(hFindFile,&local_b28);
} while (BVar2 != 0);
FindClose(hFindFile);
return 0;
```

**Expected:** returns True/False depending on whether the specified directory is a valid git repository.

### analysis: Analyzing the ransomware main (command 2)

The core logic of the ransomware is the following: The ransomware does the following: 1. It iterates through the entire user's profile directory. 2. It skips all files that are not directories. We understand this from the dwFileAttributes field of the FindFileData structure. This field is a dword that works as a multi-flag. The constants for these flags are found in the MSDN [docs][7]. The flag 0x10 corresponds to the FILE_ATTRIBUTE_DIRECTORY value and if it is set, this indicates that the curre

```c
undefined8 is_repository(char *param_1,size_t param_2)
{
  BOOL BVar1;
  char *_Dest;
  size_t sVar2;
  HANDLE hFindFile;
  undefined4 extraout_var;
  _WIN32_FIND_DATAA local_158;
  
  _Dest = (char *)malloc(param_2 + 6);
  strncpy(_Dest,param_1,param_2);
  _Dest[param_2] = '\0';
  sVar2 = strlen(_Dest);
  builtin_strncpy(_Dest + sVar2,"\\.git",6);
  hFindFile = FindFirstFileA(_Dest,&local_158);
  BVar1 = FindClose(hFindFile);
  return CONCAT71((int7)(CONCAT44(extraout_var,BVar1) >> 8),hFindFile != (HANDLE)0xffffffffffffffff)
  ;
}
```

**Expected:** returns True/False depending on whether the specified directory is a valid git repository.

### analysis: Analyzing `process_directory`

This function might appear big but what it does is recursively iterate through the repository directory, ignoring the .git folder, and further process each file. For each file, it does the following: It reads the file data into the lpBuffer_00 variable and passes it to encrypt_data. After ReadFile, NumberOfBytesRead contains the number of bytes read from the file handle. It is always a good practice to rename variables so that we have a much more clear idea of what the code does.

```c
hFile = CreateFileA(pcVar7,0xc0000000,0,(LPSECURITY_ATTRIBUTES)0x0,3,0x80,(HANDLE)0x0);
if (hFile == (HANDLE)0xffffffffffffffff) {
		exit(3);
}
DVar3 = GetFileSize(hFile,(LPDWORD)0x0);
lpBuffer_00 = calloc((ulonglong)(DVar3 + 1),1);
BVar4 = ReadFile(hFile,lpBuffer_00,DVar3,&local_1e4,(LPOVERLAPPED)0x0);
if (BVar4 == 0) {
		exit(4);
}
encrypt_data(lpBuffer_00,local_1e4,param_3,(longlong *)&local_1d8,&local_1dc,&local_1d0);
lVar10 = local_1d0;
lpBuffer = local_1d8;
DVar3 = local_1dc;
sign_data(local_1c8,(longlong)param_4,(longlong)param_3,(longlong)local_1d8,local_1dc, local_1d0);
```

### analysis: Analyzing `encrypt_data`

We now further inspect what encrypt_data does: The lines: are responsible for calculating the PKCS#7 padding byte of the plaintext. Therefore, uVar3 stores the size of the updated, padded plaintext size and pvVar2 the padded plaintext. Then, the plaintext file data are SHA256-hashed: and the result hash is stored at PlaintextSHA256Hash. Then, the actual PKCS#7 padding process is performed: Then, there is the meat of the current function we are analyzing: With some online research, we find out th

```c
void encrypt_data(void *Plaintext,uint PlaintextSize,byte *param_3,longlong *param_4,uint *param_5,
                 undefined8 *PlaintextHash)
{
    undefined8 *puVar1;
    void *pvVar2;
    undefined1 *PlaintextSHA256Hash;
    uint uVar3;
    uint uVar4;
    ulonglong uVar5;
    uint uVar6;
    undefined8 local_158;
    undefined8 uStack_150;
    byte local_148 [264];

    uVar6 = 0x10 - (PlaintextSize & 0xf);
    uVar3 = (uVar6 & 0xff) + PlaintextSize;
    *param_5 = uVar3;
    pvVar2 = calloc((ulonglong)uVar3,1);
    *param_4 = (longlong)pvVar2;
    memcpy(pvVar2,Plaintext,(ulonglong)PlaintextSize);
    PlaintextSHA256Hash = (undefined1 *)calloc(0x20,1);
    *PlaintextHash = PlaintextSHA256Hash;
    sha256((longlong)Plaintext,PlaintextSize,PlaintextSHA256Hash);
    uVar5 = (ulonglong)PlaintextSize;
    do {
        uVar4 = (int)uVar5 + 1;
        *(char *)(*param_4 + uVar5) = (char)uVar6;
        uVar5 = (ulonglong)uVar4;
    } while (uVar3 != uVar4);
    get_random((BYTE *)&local_158,0x10);
    AES_init_ctx_iv(local_148,param_3,&local_158);
    AES_CBC_encrypt_buffer((longlong)local_148,(byte *)*param_4,(byte *)(ulonglong)*param_5);
    uVar3 = *param_5;
    pvVar2 = (void *)*param_4;
    *param_5 = uVar3 + 0x10;
    pvVar2 = realloc(pvVar2,(ulonglong)(uVar3 + 0x11));
    uVar3 = *param_5;
    *param_4 = (longlong)pvVar2;
    puVar1 = (undefined8 *)((longlong)pvVar2 + (ulonglong)(uVar3 - 0x10));
    *puVar1 = local_158;
    puVar1[1] = uStack_150;
    return;
}
```

### analysis: Analyzing `encrypt_data` (command 2)

We now further inspect what encrypt_data does: The lines: are responsible for calculating the PKCS#7 padding byte of the plaintext. Therefore, uVar3 stores the size of the updated, padded plaintext size and pvVar2 the padded plaintext. Then, the plaintext file data are SHA256-hashed: and the result hash is stored at PlaintextSHA256Hash. Then, the actual PKCS#7 padding process is performed: Then, there is the meat of the current function we are analyzing: With some online research, we find out th

```c
uVar6 = 0x10 - (PlaintextSize & 0xf);
uVar3 = (uVar6 & 0xff) + PlaintextSize;
pvVar2 = calloc((ulonglong)uVar3,1);
```

### analysis: Analyzing `encrypt_data` (command 3)

We now further inspect what encrypt_data does: The lines: are responsible for calculating the PKCS#7 padding byte of the plaintext. Therefore, uVar3 stores the size of the updated, padded plaintext size and pvVar2 the padded plaintext. Then, the plaintext file data are SHA256-hashed: and the result hash is stored at PlaintextSHA256Hash. Then, the actual PKCS#7 padding process is performed: Then, there is the meat of the current function we are analyzing: With some online research, we find out th

```c
PlaintextSHA256Hash = (undefined1 *)calloc(0x20,1);
*PlaintextHash = PlaintextSHA256Hash;
sha256((longlong)Plaintext,PlaintextSize,PlaintextSHA256Hash);
```

### analysis: Analyzing `sign_data`

There is a lot going on here. To begin with, nn_init_from_buf is a function of the libecc library and as the name implies, it receives an unsigned byte string as an argument and converts it to libecc's numeric data type nn. This function accesses some offsets of the CurveParameters variable which indicates that CurveParameters is a struct. Researching at the online library, it seems that we are right and the structure of the curve parameters is defined [here][9]. However, it is still hard to fig

```c
void sign_data(undefined1 *param_1,longlong CurveParameters,longlong AES_KEY,
              longlong EncryptedDataBuffer,uint EncryptedDataSize,longlong PlaintextHash)
{
    undefined1 local_678 [32];
    undefined1 local_658 [16];
    undefined8 local_648;
    undefined8 uStack_640;

    ... REDACTED variable declaration ...
  
    sha256(EncryptedDataBuffer,EncryptedDataSize,EncryptedDataHash);
    nn_init_from_buf((undefined1 (*) [16])EncryptedDataHash_nn,(longlong)EncryptedDataHash,0x20);
    nn_init_from_buf((undefined1 (*) [16])AES_KEY_nn,AES_KEY,0x20);
    nn_init_from_buf((undefined1 (*) [16])PlaintextHash_nn,PlaintextHash,0x20);
    local_658._0_8_ = *(undefined8 *)(CurveParameters + 0x6f0);
    local_658._8_8_ = *(undefined8 *)(CurveParameters + 0x6f8);
    local_648 = *(undefined8 *)(CurveParameters + 0x700);
    uStack_640 = *(undefined8 *)(CurveParameters + 0x708);
    local_638 = *(undefined8 *)(CurveParameters + 0x710);
    uStack_630 = *(undefined8 *)(CurveParameters + 0x718);
    local_628 = *(undefined8 *)(CurveParameters + 0x720);
    uStack_620 = *(undefined8 *)(CurveParameters + 0x728);
    local_618 = *(undefined8 *)(CurveParameters + 0x730);
    uStack_610 = *(undefined8 *)(CurveParameters + 0x738);
    local_608 = *(undefined8 *)(CurveParameters + 0x740);
    uStack_600 = *(undefined8 *)(CurveParameters + 0x748);
    local_5f8 = *(undefined8 *)(CurveParameters + 0x750);
    uStack_5f0 = *(undefined8 *)(CurveParameters + 0x758);
    prj_pt_mul((undefined1 (*) [16])local_1c8,(undefined1 (*) [16])PlaintextHash_nn,
               (undefined1 (*) [16])(CurveParameters + 0x560));
    prj_pt_to_aff((undefined1 (*) [16])local_2d8,(undefined1 (*) [16])local_1c8);
    nn_mod_sub((undefined1 (*) [16])local_3b8,(undefined1 (*) [16])EncryptedDataHash_nn,
               (undefined1 (*) [16])local_2d8,&local_658);
    nn_modinv_fermat((undefined1 (*) [16])local_508,(undefined1 (*) [16])AES_KEY_nn,&local_658);
    nn_mod_sub((undefined1 (*) [16])local_498,(undefined1 (*) [16])PlaintextHash_nn,
               (undefined1 (*) [16])local_3b8,&local_658);
    nn_mod_mul((undefined1 (*) [16])local_348,(undefined1 (*) [16])local_508,
               (undefined1 (*) [16])local_498,&local_658);
    nn_export_to_buf(param_1,0x20,(longlong)local_3b8);
    nn_export_to_buf(param_1 + 0x20,0x20,(longlong)local_348);
    return;
}
```

## Source

- Repository: `hackthebox/business-ctf-2025`
- Path: `crypto/Curveware/README.md`
- Commit: `2fe100549cd0f344d2fd4bb055fb4df0679aecec`
- URL: https://github.com/hackthebox/business-ctf-2025/blob/2fe100549cd0f344d2fd4bb055fb4df0679aecec/crypto/Curveware/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
