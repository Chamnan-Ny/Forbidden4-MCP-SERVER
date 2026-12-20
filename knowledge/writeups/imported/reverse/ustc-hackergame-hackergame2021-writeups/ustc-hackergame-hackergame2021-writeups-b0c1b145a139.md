# hackergame2021 - Frankss

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E78457628C56586C`
> Repository: USTC-Hackergame/hackergame2021-writeups
> Original path: players/Frankss/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2021-writeups/blob/080dd9779d857ac1f1483688c8b1892b038f6da2/players/Frankss/README.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Unknown
**Difficulty:** 

## Description

CTF快速签到指南： 使用QQ/TIM的热键 ctrl+alt+a 截图后，使用文字识别快速得到一堆16进制字符 点击复制，然后粘贴到CyberChef里(强大的编码加密工具，推荐缓存后本地使用) 将from hex解码方式拖到配方栏 就得到了输出的flag

## Concept

CTF快速签到指南： 使用QQ/TIM的热键 ctrl+alt+a 截图后，使用文字识别快速得到一堆16进制字符 点击复制，然后粘贴到CyberChef里(强大的编码加密工具，推荐缓存后本地使用) 将from hex解码方式拖到配方栏 就得到了输出的flag

## Objective

Reproduce the documented solution for hackergame2021 - Frankss and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 超OI的writeup模拟器
- 超OI的writeup模拟器 (command 2)
- 超OI的writeup模拟器 (command 3)

## Tools

python, cyberchef, ida

## Phases

### analysis: 超OI的writeup模拟器

"240题，逆向两分钟，交题半小时（指正确的答案每5秒只能交一个）" IDA打开0.bin，去main函数F5一下得到反汇编的C代码： 得知正确的code为16字节长，然后把code的前8字节后8字节分别作为参数传到子函数里，双击sub_1430跟进： 传入的四个参数中，a1，a2只用于初始化i a3，a4的所有运算都与i无关，只与a3，a4本身有关 涉及a3，a4的运算只有& | ^三种和 * 乘法 最后的返回值是a4 != 0 如果运算只有 & | ^ 三种 就可以逐位爆破求出答案（因为每一位都是互不影响的，所以可以逐位修改a3和a4，如果最后结果的对应位也是0，就得到了正确的输入） 比如 a3 = 0xdeadbeefcafebabe, a4 = 0x1234567890abcdef 时，最后的运算为0xaaaaaaaaaaaaaaaa != 0 我们改变 a3 和 a4 的第一个字节，即a3的de，a4的12部分 遍历所有结果，一定有一个结果，使得最后运算的第一个字节也为0，即0x00aaaaaaaaaaaaaa != 0 重复这个过程，最终可以试得最后的运算变为0x00000

```c
__int64 __fastcall main(int a1, char **a2, char **a3)
{
  size_t n; // [rsp+8h] [rbp-18h] BYREF
  char *lineptr; // [rsp+10h] [rbp-10h] BYREF
  __ssize_t v6; // [rsp+18h] [rbp-8h]

  lineptr = 0LL;
  printf("Input code: ");
  v6 = getline(&lineptr, &n, stdin);
  if ( v6 != 17 || sub_1430(*(_QWORD *)lineptr, *((_QWORD *)lineptr + 1)) )
    puts("Wrong code");
  else
    puts("Correct code");
  return 0LL;
}
```

### analysis: 超OI的writeup模拟器 (command 2)

"240题，逆向两分钟，交题半小时（指正确的答案每5秒只能交一个）" IDA打开0.bin，去main函数F5一下得到反汇编的C代码： 得知正确的code为16字节长，然后把code的前8字节后8字节分别作为参数传到子函数里，双击sub_1430跟进： 传入的四个参数中，a1，a2只用于初始化i a3，a4的所有运算都与i无关，只与a3，a4本身有关 涉及a3，a4的运算只有& | ^三种和 * 乘法 最后的返回值是a4 != 0 如果运算只有 & | ^ 三种 就可以逐位爆破求出答案（因为每一位都是互不影响的，所以可以逐位修改a3和a4，如果最后结果的对应位也是0，就得到了正确的输入） 比如 a3 = 0xdeadbeefcafebabe, a4 = 0x1234567890abcdef 时，最后的运算为0xaaaaaaaaaaaaaaaa != 0 我们改变 a3 和 a4 的第一个字节，即a3的de，a4的12部分 遍历所有结果，一定有一个结果，使得最后运算的第一个字节也为0，即0x00aaaaaaaaaaaaaa != 0 重复这个过程，最终可以试得最后的运算变为0x00000

```c
__int64 __fastcall sub_1430(__int64 a1, __int64 a2)
{
  return sub_1160(0xEE697E6683F11AC7LL, 0x4960EFDF0E7E4CA0LL, a1, a2);
}
```

### analysis: 超OI的writeup模拟器 (command 3)

"240题，逆向两分钟，交题半小时（指正确的答案每5秒只能交一个）" IDA打开0.bin，去main函数F5一下得到反汇编的C代码： 得知正确的code为16字节长，然后把code的前8字节后8字节分别作为参数传到子函数里，双击sub_1430跟进： 传入的四个参数中，a1，a2只用于初始化i a3，a4的所有运算都与i无关，只与a3，a4本身有关 涉及a3，a4的运算只有& | ^三种和 * 乘法 最后的返回值是a4 != 0 如果运算只有 & | ^ 三种 就可以逐位爆破求出答案（因为每一位都是互不影响的，所以可以逐位修改a3和a4，如果最后结果的对应位也是0，就得到了正确的输入） 比如 a3 = 0xdeadbeefcafebabe, a4 = 0x1234567890abcdef 时，最后的运算为0xaaaaaaaaaaaaaaaa != 0 我们改变 a3 和 a4 的第一个字节，即a3的de，a4的12部分 遍历所有结果，一定有一个结果，使得最后运算的第一个字节也为0，即0x00aaaaaaaaaaaaaa != 0 重复这个过程，最终可以试得最后的运算变为0x00000

```c
__int64 __fastcall sub_1160(__int64 a1, __int64 a2, __int64 a3, __int64 a4){
  __int64 v4; // rdi
  __int64 i; // [rsp+8h] [rbp-40h]

  for ( i = a1 - a2; ; i *= 0xF0E6BC2DDFEE78ADLL ){
    while ( 1 ){
      while ( 1 ){
        while ( i  (__int64)0xD3B3C1CEF93D7B4DLL ){
            if ( i == 0xD3B3C1CEF93D7B4ELL ){
              i = 0x52F23E8969C2801DLL;
              a4 &= a4 ^ a3;
            }
            else{
              if ( i != 0x3EFE1C0777D6E54DLL )
                goto LABEL_2;
              i = 0x52F23E8969C2801DLL;
              a4 |= a4 ^ a3;
            }
          }
          else if ( i == 0x8CA820EA5F9B11E7LL ){
            i = 0x52F23E8969C2801DLL;
            a4 = (a3 & 0xF3D1FC9F52BCE9D5LL ^ 0x6351680740244850LL | (0xF3D1FC9F52BCE9D5LL * a3) ^ 0xB4D5F4C47EA1D3D8LL | a4 & 0xABF973B8D649DE1DLL ^ 0x290840304440D009LL | (0xABF973B8D649DE1DLL * a4) ^ 0x2B029929B46CEE25LL) != 0;
          }
          else{
            if ( i != 0xB1A8A5724C934576LL )
              goto LABEL_2;
            i = 0x52F23E8969C2801DLL;
            a4 += a3;
          }
        }
        if ( i <= 0x6DB42F717E691C9ALL )
          break;
        if ( i == 0x6DB42F717E691C9BLL ){
          i = 0x52F23E8969C2801DLL;
          a4 ^= a3;
        }
        else{
          if ( i != 0x7722E987DC9B424CLL )
            goto LABEL_2;
          i = 0x52F23E8969C2801DLL;
          a4 = a3;
        }
      }
      if ( i != 0x448F67D7354C4BC6LL )
        break;
      i = 0x52F23E8969C2801DLL;
      a4 *= a4 ^ a3;
    }
    if ( i == 0x52F23E8969C2801DLL )
      break;
LABEL_2:
    v4 = a3 ^ ((a4 ^ 0x128D0211808990LL) & 0x8DA9D2B1587A9B4LL | 1);
    a3 = a4;
    a4 = v4;
  }
  return a4;
}
```

## Source

- Repository: `USTC-Hackergame/hackergame2021-writeups`
- Path: `players/Frankss/README.md`
- Commit: `080dd9779d857ac1f1483688c8b1892b038f6da2`
- URL: https://github.com/USTC-Hackergame/hackergame2021-writeups/blob/080dd9779d857ac1f1483688c8b1892b038f6da2/players/Frankss/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
