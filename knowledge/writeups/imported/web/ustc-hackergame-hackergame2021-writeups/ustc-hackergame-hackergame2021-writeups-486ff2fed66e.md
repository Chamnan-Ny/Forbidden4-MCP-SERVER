# 密码生成器

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-550075D6298F5ABD`
> Repository: USTC-Hackergame/hackergame2021-writeups
> Original path: official/密码生成器/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2021-writeups/blob/080dd9779d857ac1f1483688c8b1892b038f6da2/official/密码生成器/README.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** Unknown
**Difficulty:** 

## Description

题目分类：binary 题目分值：300 题目链接：http://{target_ip}:15002/?token=<REDACTED_SECRET> 小 T 最近又写了一个 web 应用。 他发现很多用户都喜欢设置弱密码，于是决定让所有用户的密码都必须是 16 位长，并且各种符号都要有。为了让大家可以方便生成这样的密码，他还写了一个密码生成器，让用户可以生成符合规则的密码。 但这样果真安全吗？

## Concept

题目分类：binary 题目分值：300 题目链接：http://{target_ip}:15002/?token=<REDACTED_SECRET> 小 T 最近又写了一个 web 应用。 他发现很多用户都喜欢设置弱密码，于是决定让所有用户的密码都必须是 16 位长，并且各种符号都要有。为了让大家可以方便生成这样的密码，他还写了一个密码生成器，让用户可以生成符合规则的密码。 但这样果真安全吗？

## Objective

Reproduce the documented solution for 密码生成器 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 逆向过程
- 逆向过程 (command 2)
- 逆向过程 (command 3)
- 附录

## Tools

python, strings, file, john, ghidra, radare2

## Phases

### analysis: 逆向过程

直接拖 IDA/Ghidra 里面是不行的——我加了 UPX 压缩壳（目的并非为了阻挠逆向，只是因为静态链接之后的程序文件太大了，我想在分发的时候弄小一点）。怎么判断是 UPX？我使用的是 Detect It Easy。 到 UPX 官网下载，然后 upx -d generator.exe 即可： 得到的解压后的文件大约 15 MB（可以再拖进 Detect It Easy 看看），可以拖进反编译器了——但是直接拖的结果是：根本找不到程序的逻辑在哪里。因为是静态编译，大量 Qt 的代码也被编译了进去，场面非常混乱。 这种情况下一个方便的办法是找 UI 中出现的字符串，但是鉴于（据我所知）IDA/Ghidra 找 UTF-8 中文字符串的表现并不算好，所以这里搜索字符串我想用 radare2 先看看位置。 可以得到 UI 中出现的字符串是 UTF-8 的。因为我也不太会用 radare2 进行下一步分析，所以接下来的题解还是用 IDA（ 在操作前，将 IDA Options -> General -> Strings 里 Default 8-bit 改成 UTF-8。定位到 0x00f5

```bash
PS C:\path\to\upx> ./upx -d ..\generator.exe
                       Ultimate Packer for eXecutables
                          Copyright (C) 1996 - 2020
UPX 3.96w       Markus Oberhumer, Laszlo Molnar & John Reiser   Jan 23rd 2020

        File size         Ratio      Format      Name
   --------------------   ------   -----------   -----------
  16154112 <-   6869504   42.52%    win64/pe     generator.exe

Unpacked 1 file.
```

### analysis: 逆向过程 (command 2)

直接拖 IDA/Ghidra 里面是不行的——我加了 UPX 压缩壳（目的并非为了阻挠逆向，只是因为静态链接之后的程序文件太大了，我想在分发的时候弄小一点）。怎么判断是 UPX？我使用的是 Detect It Easy。 到 UPX 官网下载，然后 upx -d generator.exe 即可： 得到的解压后的文件大约 15 MB（可以再拖进 Detect It Easy 看看），可以拖进反编译器了——但是直接拖的结果是：根本找不到程序的逻辑在哪里。因为是静态编译，大量 Qt 的代码也被编译了进去，场面非常混乱。 这种情况下一个方便的办法是找 UI 中出现的字符串，但是鉴于（据我所知）IDA/Ghidra 找 UTF-8 中文字符串的表现并不算好，所以这里搜索字符串我想用 radare2 先看看位置。 可以得到 UI 中出现的字符串是 UTF-8 的。因为我也不太会用 radare2 进行下一步分析，所以接下来的题解还是用 IDA（ 在操作前，将 IDA Options -> General -> Strings 里 Default 8-bit 改成 UTF-8。定位到 0x00f5

```bash
r2 generator_unpacked.exe
 -- what happens in #radare, stays in #radare
[0x004014b0]> iz | grep 生成
10    0x00b56311 0x00f58111 5    16   .rdata  utf8    密码生成器 blocks=CJK Unified Ideographs
[0x004014b0]> iz | grep 复制
9     0x00b562fe 0x00f580fe 6    19   .rdata  utf8    复制到剪贴板 blocks=CJK Unified Ideographs
[0x004014b0]> axt 0x00f580fe
fcn.00649930 0x649b5b [DATA] lea rcx, [0x00f580fe]
[0x004014b0]> axt 0x00f58111
fcn.00649930 0x649e54 [DATA] lea rcx, [0x00f58111]
[0x004014b0]> afl | grep fcn.00649930
0x00649930   30 1562 -> 1540 fcn.00649930
```

### analysis: 逆向过程 (command 3)

直接拖 IDA/Ghidra 里面是不行的——我加了 UPX 压缩壳（目的并非为了阻挠逆向，只是因为静态链接之后的程序文件太大了，我想在分发的时候弄小一点）。怎么判断是 UPX？我使用的是 Detect It Easy。 到 UPX 官网下载，然后 upx -d generator.exe 即可： 得到的解压后的文件大约 15 MB（可以再拖进 Detect It Easy 看看），可以拖进反编译器了——但是直接拖的结果是：根本找不到程序的逻辑在哪里。因为是静态编译，大量 Qt 的代码也被编译了进去，场面非常混乱。 这种情况下一个方便的办法是找 UI 中出现的字符串，但是鉴于（据我所知）IDA/Ghidra 找 UTF-8 中文字符串的表现并不算好，所以这里搜索字符串我想用 radare2 先看看位置。 可以得到 UI 中出现的字符串是 UTF-8 的。因为我也不太会用 radare2 进行下一步分析，所以接下来的题解还是用 IDA（ 在操作前，将 IDA Options -> General -> Strings 里 Default 8-bit 改成 UTF-8。定位到 0x00f5

```c
size_t *__fastcall sub_BC9320(__int64 a1, float a2, __int64 a3, __int64 a4, __int64 a5, __int64 a6, __int64 a7, int a8, int a9, char a10)
{
  __int64 v10; // rdx
  size_t *v11; // rcx
  size_t *v12; // rbp
  __int64 v13; // rsi
  bool v14; // zf
  unsigned int v15; // eax
  signed __int64 v16; // rdx
  unsigned int v17; // ecx
  __int64 v18; // rdx
  int v19; // ecx
  int v20; // er12
  __int64 v21; // rcx
  __int64 v22; // rdx
  size_t v23; // rax
  bool v24; // sf
  unsigned __int8 v25; // of
  _WORD *v26; // rax
  __int16 v27; // r14
  float v28; // xmm0_4
  float v29; // xmm6_4
  __int64 v30; // rdx
  signed int v31; // edx
  char v32; // al
  size_t v33; // rcx
  signed __int32 v34; // et0
  __time64_t *v35; // rcx
  signed __int32 v36; // et0
  __time64_t *v38; // [rsp+28h] [rbp-13F0h]
  size_t v39; // [rsp+30h] [rbp-13E8h]
  __int64 v40; // [rsp+9F0h] [rbp-A28h]
  __int64 v41; // [rsp+A00h] [rbp-A18h]
  char v42; // [rsp+A08h] [rbp-A10h]

  sub_446270(a1);
  v12 = v11;
  v13 = v10;
  if ( *(_DWORD *)(v10 + 32) > 30));
    if ( ++v16 == 624 )
      break;
    v17 = *((_DWORD *)&v39 + v16 - 1);
  }
  v40 = 624LL;
  v41 = 4575657221408423936LL;
  memcpy(qword_11E9580, (const void *)v13, (size_t)&v39);
  while ( 1 )
  {
    v19 = *(_DWORD *)(v13 + 32);
    v39 = (size_t)qword_11E9580;
    if ( v19 > 0 )
    {
      v20 = 0;
      while ( 1 )
      {
        v27 = 0;
        sub_ED13F0(qword_11E9580, v13, v18, &v42);
        v28 = a2 * (float)(*((float *)&v41 + 1) - *(float *)&v41);
        v29 = v28 + *(float *)&v41;
        sub_ED13F0(qword_11E9580, v13, v30, &v42);
        v31 = *((_DWORD *)v38 + 1);
        a2 = (float)((float)((float)(v28 * (float)(*((float *)&v41 + 1) - *(float *)&v41)) + *(float *)&v41) * v29)
           * (float)v31;
        if ( (signed int)a2  1u )
          break;
        v21 = *(signed int *)(v39 + 4);
        v22 = (unsigned int)(v21 + 2);
        if ( (unsigned int)v22 > (*(_DWORD *)(v39 + 8) & 0x7FFFFFFFu) )
          goto LABEL_17;
LABEL_18:
        ++v20;
        *(_DWORD *)(v23 + 4) = v21 + 1;
        v18 = 0LL;
        v25 = __OFSUB__(*(_DWORD *)(v13 + 32), v20);
        v14 = *(_DWORD *)(v13 + 32) == v20;
        v24 = *(_DWORD *)(v13 + 32) - v20 < 0;
        v26 = (_WORD *)(*(_QWORD *)(v23 + 16) + v23 + 2 * v21);
        *v26 = v27;
        v26[1] = 0;
        if ( (unsigned __int8)(v24 ^ v25) | v14 )
          goto LABEL_23;
      }
      v22 = (unsigned int)(*(_DWORD *)(v39 + 4) + 2);
LABEL_17:
      sub_B20AD0(qword_11E9580, v13, v22, &v39, 1LL);
      v23 = v39;
      v21 = *(signed int *)(v39 + 4);
      goto LABEL_18;
    }
LABEL_23:
    v32 = sub_BC91C0(qword_11E9580, v13, &v39, v13);
    v33 = v39;
    if ( v32 )
      break;
    if ( *(_DWORD *)v39 )
    {
      if ( *(_DWORD *)v39 == -1 )
        continue;
      v34 = _InterlockedSub((volatile signed __int32 *)v39, 1u);
      v33 = v39;
      if ( v34 )
        continue;
    }
    sub_64A030(qword_11E9580, v13, 2LL, v33, 8LL);
  }
  *v12 = v39;
  v39 = (size_t)qword_11E9580;
  if ( !LODWORD(qword_11E9580[0])
    || LODWORD(qword_11E9580[0]) != -1 && !_InterlockedSub((volatile signed __int32 *)qword_11E9580, 1u) )
  {
    sub_64A030(qword_11E9580, v13, 2LL, v39, 8LL);
  }
  v35 = v38;
  if ( !*(_DWORD *)v38
    || *(_DWORD *)v38 != -1 && (v36 = _InterlockedSub((volatile signed __int32 *)v38, 1u), v35 = v38, !v36) )
  {
    sub_64A030(qword_11E9580, v13, 2LL, v35, 8LL);
  }
  return v12;
}
```

### analysis: 附录

就算修了这个大问题，这个密码生成器仍然不是很安全。因为逻辑是按照开头给的链接里的描述模仿的，另一个问题也顺便「模仿」了过来： 这里得到的「随机 index」pos 事实上分布并不随机，而是会更偏向于偏小的值。具体的数学分析链接里有，这里就不重复了。

```cpp
for (auto i = 0; i < status.length; i++)
{
    auto r1 = mtrand();
    auto r2 = mtrand();
    auto pos = int(r1 * r2 * alphabet.length());
    password += alphabet[pos];
}
```

## Source

- Repository: `USTC-Hackergame/hackergame2021-writeups`
- Path: `official/密码生成器/README.md`
- Commit: `080dd9779d857ac1f1483688c8b1892b038f6da2`
- URL: https://github.com/USTC-Hackergame/hackergame2021-writeups/blob/080dd9779d857ac1f1483688c8b1892b038f6da2/official/密码生成器/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
