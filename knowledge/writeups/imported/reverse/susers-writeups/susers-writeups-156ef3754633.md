# Write up

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B5124E528A7DC44D`
> Repository: susers/Writeups
> Original path: 2018/RedHat CTF/Reverse/wcm/Write-up.md
> Source: https://github.com/susers/Writeups/blob/2b7977525e55889777895ac24b38ec87ca923d70/2018/RedHat%20CTF/Reverse/wcm/Write-up.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** 2018
**Difficulty:** 

## Description

Step 0x00 第一步还是检测字符串长度 step 0x01 然后分析 sub_4013B0 byte_403370 是由伪随机产生的，可以用同样的种子生成伪随机，或者动态调试dump出来，这个就是下面算法用到的密钥 后面的算法是 SM4 算法原理 验证数据的提取和icm相同，dump出来之后通过异或还原为SM4算法的密文 解密脚本

## Concept

Step 0x00 第一步还是检测字符串长度 step 0x01 然后分析 sub_4013B0 byte_403370 是由伪随机产生的，可以用同样的种子生成伪随机，或者动态调试dump出来，这个就是下面算法用到的密钥 后面的算法是 SM4 算法原理 验证数据的提取和icm相同，dump出来之后通过异或还原为SM4算法的密文 解密脚本

## Objective

Reproduce the documented solution for Write up and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Steps
- Steps (command 2)

## Tools

file, ida

## Phases

### analysis: Steps

Step 0x00 第一步还是检测字符串长度 step 0x01 然后分析 sub_4013B0 byte_403370 是由伪随机产生的，可以用同样的种子生成伪随机，或者动态调试dump出来，这个就是下面算法用到的密钥 后面的算法是 SM4 算法原理 验证数据的提取和icm相同，dump出来之后通过异或还原为SM4算法的密文 解密脚本

Documented artifact:
int __cdecl main(int argc, const char **argv, const char **envp)
{
  FILE *v3; // eax
  char v5; // [esp+1h] [ebp-55h]
  char Buf; // [esp+2h] [ebp-54h]
  char Dst; // [esp+3h] [ebp-53h]
  char v8; // [esp+2Ch] [ebp-2Ah]
  char v9; // [esp+2Dh] [ebp-29h]

  Buf = 0;
  memset(&Dst, 0, 0x4Fu);
  puts("Input You Flag");
  v3 = _iob_func();
  fgets(&Buf, 44, v3);
  if ( v8 != 10 )
    return -1;
  v9 = 0;
  *(&v5 + strlen(&Buf)) = 0;
  if ( strlen(&Buf) != 42 )
    return -1;
  if ( sub_4013B0(&Buf, 42) == 1 )
    printf("You are Right!\n");
  return 0;
}

### analysis: Steps (command 2)

Step 0x00 第一步还是检测字符串长度 step 0x01 然后分析 sub_4013B0 byte_403370 是由伪随机产生的，可以用同样的种子生成伪随机，或者动态调试dump出来，这个就是下面算法用到的密钥 后面的算法是 SM4 算法原理 验证数据的提取和icm相同，dump出来之后通过异或还原为SM4算法的密文 解密脚本

Documented artifact:
signed int __fastcall sub_4013B0(const char *a1, int a2)
{
  int v2; // ebx
  signed int v3; // esi
  const char *v4; // ecx
  int v5; // esi
  int v6; // ebx
  unsigned __int8 *v7; // edi
  int v8; // ecx
  signed int v9; // eax
  int v11; // [esp+Ch] [ebp-90h]
  const char *v12; // [esp+10h] [ebp-8Ch]
  char v13; // [esp+18h] [ebp-84h]

  v12 = a1;
  v11 = a2;
  v2 = a2 % 16;
  srand(0x2872DD1Bu);
  v3 = 0;
  do
    byte_403370[v3++] = rand();
  while ( v3  0 )
    memset((void *)&v12[v11], 0xFFu, 16 - v2);
  v4 = v12;
  v5 = strlen(v12);
  v6 = v5 / 16;
  if ( v5 / 16 > 0 )
  {
    v7 = (unsigned __int8 *)v12;
    do
    {
      sub_401000(&v13);
      sub_401190(v8, v7, v7);
      v7 += 16;
      --v6;
    }
    while ( v6 );
    v4 = v12;
  }
  if ( v5 = v5 )
      return 1;
  }
  return -1;
}

## Source

- Repository: `susers/Writeups`
- Path: `2018/RedHat CTF/Reverse/wcm/Write-up.md`
- Commit: `2b7977525e55889777895ac24b38ec87ca923d70`
- URL: https://github.com/susers/Writeups/blob/2b7977525e55889777895ac24b38ec87ca923d70/2018/RedHat%20CTF/Reverse/wcm/Write-up.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
