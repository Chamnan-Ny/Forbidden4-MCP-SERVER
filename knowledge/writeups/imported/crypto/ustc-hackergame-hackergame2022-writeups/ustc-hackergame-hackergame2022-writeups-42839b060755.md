# 不可加密的异世界

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B9386A5C9A22F490`
> Repository: USTC-Hackergame/hackergame2022-writeups
> Original path: players/cvhc/不可加密的异世界.md
> Source: https://github.com/USTC-Hackergame/hackergame2022-writeups/blob/8dd02cd4a1e1208d9e6e2c2c84953ef85845af07/players/cvhc/不可加密的异世界.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

显然是考察 block cipher 模式，打开维基百科看图复习一下…… 读代码，要求是 enc(message) == message，即密文等于明文。而明文长度是 14 byte + len(name) + padding，如果 name 长度为 1，用 AES block cipher 的话实际上只有一个 block。现在明文/密文已知，key 随便选，倒推 IV 很容易。 我选择了 AES-OFB，也就是 cipher = plaintext xor enc(IV)，使得 enc(IV) 为全 0 即可。随便选个 key，解一下需要的 IV： 输入所需要的完整 key + IV 就是：

## Concept

显然是考察 block cipher 模式，打开维基百科看图复习一下…… 读代码，要求是 enc(message) == message，即密文等于明文。而明文长度是 14 byte + len(name) + padding，如果 name 长度为 1，用 AES block cipher 的话实际上只有一个 block。现在明文/密文已知，key 随便选，倒推 IV 很容易。 我选择了 AES-OFB，也就是 cipher = plaintext xor enc(IV)，使得 enc(IV) 为全 0 即可。随便选个 key，解一下需要的 IV： 输入所需要的完整 key + IV 就是：

## Objective

Reproduce the documented solution for 不可加密的异世界 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 疏忽的神
- 疏忽的神 (command 2)
- 严苛的神

## Phases

### analysis: 疏忽的神

显然是考察 block cipher 模式，打开维基百科看图复习一下…… 读代码，要求是 enc(message) == message，即密文等于明文。而明文长度是 14 byte + len(name) + padding，如果 name 长度为 1，用 AES block cipher 的话实际上只有一个 block。现在明文/密文已知，key 随便选，倒推 IV 很容易。 我选择了 AES-OFB，也就是 cipher = plaintext xor enc(IV)，使得 enc(IV) 为全 0 即可。随便选个 key，解一下需要的 IV： 输入所需要的完整 key + IV 就是：

Documented artifact:
>>> codecs.encode(Magic_box('AES', 'ECB', b'01234567ABCDEFGH').auto_dec(bytearray(16)), 'hex')
b'932d7e81fae63fe5d21bb3a25e8b8e11'

### analysis: 疏忽的神 (command 2)

显然是考察 block cipher 模式，打开维基百科看图复习一下…… 读代码，要求是 enc(message) == message，即密文等于明文。而明文长度是 14 byte + len(name) + padding，如果 name 长度为 1，用 AES block cipher 的话实际上只有一个 block。现在明文/密文已知，key 随便选，倒推 IV 很容易。 我选择了 AES-OFB，也就是 cipher = plaintext xor enc(IV)，使得 enc(IV) 为全 0 即可。随便选个 key，解一下需要的 IV： 输入所需要的完整 key + IV 就是：

Documented artifact:
>>> codecs.encode(b'01234567ABCDEFGH', 'hex') + b'932d7e81fae63fe5d21bb3a25e8b8e11'
b'30313233343536374142434445464748932d7e81fae63fe5d21bb3a25e8b8e11'

### analysis: 严苛的神

这次要求 enc(enc(message)) == message，即重复加密两次恢复明文。有这个性质的是 DES weak keys。这次增加的一点麻烦是 key 是输入字符串的 CRC128 校验。 当我开始琢磨这个 crc128 函数怎么逆向时，很快注意到传全 1 bit 的话，输出也是全 1： 而在忽略 parity bit 的情况下，这就是个 DES weak key（实际上带正确 parity bit 的 key 应当是 0xFEFEFEFEFEFEFEFE）。

Documented artifact:
>>> long_to_bytes(crc128(b'\xff' * 16))
b'\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff'

## Source

- Repository: `USTC-Hackergame/hackergame2022-writeups`
- Path: `players/cvhc/不可加密的异世界.md`
- Commit: `8dd02cd4a1e1208d9e6e2c2c84953ef85845af07`
- URL: https://github.com/USTC-Hackergame/hackergame2022-writeups/blob/8dd02cd4a1e1208d9e6e2c2c84953ef85845af07/players/cvhc/不可加密的异世界.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
