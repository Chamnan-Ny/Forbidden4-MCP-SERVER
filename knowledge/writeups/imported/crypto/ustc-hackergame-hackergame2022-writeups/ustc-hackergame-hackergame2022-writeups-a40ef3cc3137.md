# nbnbnb

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DF792125D1BCC1FE`
> Repository: USTC-Hackergame/hackergame2022-writeups
> Original path: players/nbnbnb/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2022-writeups/blob/8dd02cd4a1e1208d9e6e2c2c84953ef85845af07/players/nbnbnb/README.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Unknown
**Difficulty:** 

## Description

编译器没有运行在沙箱里，使用 .incbin 指挥编译器读取文件即可。 感兴趣的网友们可以尝试考一下古，BCTF 2015 上有一道基本一样的，叫 HDOJ 的题目，它叫这个名字当然是有原因的 🤔

## Concept

编译器没有运行在沙箱里，使用 .incbin 指挥编译器读取文件即可。 感兴趣的网友们可以尝试考一下古，BCTF 2015 上有一道基本一样的，叫 HDOJ 的题目，它叫这个名字当然是有原因的 🤔

## Objective

Reproduce the documented solution for nbnbnb and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 不可加密的异世界
- 置换魔群
- 置换魔群 (command 2)
- 你先别急

## Tools

python, pwntools, gdb, pycryptodome, sage

## Phases

### analysis: 不可加密的异世界

Part 1 和 Part 2 都是任选 {AES,DES}-{ECB,CBC,CFB,OFB,CTR}，随后构造 key 和 IV 使得之后某个指定位置的块加密之后跟原文一样。 这很容易通过合理利用会把明文 or 密文和我们能通过 IV 控制的东西 xor 在一起的各种 mode 来实现，详见这个 wikipedia 页面，如果看了还是没懂，建议再看一遍。 翻了翻 writeup，Part 1 和 Part 2 其他选手基本都是使用 CBC 做的，实际上用 OFB 或者 CTR 做要稍微方便点：这两个 mode 工作的时候都是类似流密码的模式，输入的消息无论是明文还是密文都不会反馈进滚动的 IV 里，因此也不需要知道消息是什么。 具体构造上，设题目要求第 n 块加密之后不变，OFB 只需要把 00 00 .. 00 解密 n 次作为 IV 即可让第 n 块的 xorpad 为全 0；CTR 则是把 00 00 .. 00 解密一次，然后减去 (n-1) 即可。 后面的代码里使用的是 OFB。 Part 3 是个小 quiz，去 wikipedia 上贴个 DES weak key 来

```python
from pwn import *
from Crypto.Cipher import AES
from Crypto.Util.number import long_to_bytes, bytes_to_long
import crcsolver

r = remote("{target_ip}", 10110)
r.sendlineafter(b"Please input your token: ", read("../token").strip())

# 1
r.sendlineafter(b"> choice: ", b"1")
r.sendlineafter(b"> name: ", b"a")
r.sendlineafter(b"> algo: ", b"AES")
r.sendlineafter(b"> mode: ", b"OFB")
key = b"\x00" * 16
iv = AES.new(key=key, mode=AES.MODE_ECB).decrypt(b"\x00" * 16)
assert AES.new(key=key, iv=iv, mode=AES.MODE_OFB).encrypt(b"A" * 16) == b"A" * 16
r.sendlineafter(b"> hex keys: ", (key+iv).hex().encode())
r.recvuntil(b"Well done\n")
flag1 = r.recvline()
log.success(f"flag1: {flag1.decode()}")

# 2
r.sendlineafter(b"> choice: ", b"2")
r.sendlineafter(b"> name: ", b"a")
r.sendlineafter(b"> algo: ", b"AES")
r.sendlineafter(b"> mode: ", b"OFB")
key = b"\x00" * 16
cipher = AES.new(key=key, mode=AES.MODE_ECB)
cur = b"\x00" * 16
for i in range(10):
    cur = cipher.decrypt(cur)
    r.sendlineafter(b"> hex keys: ", (key+cur).hex().encode())
r.recvuntil(b"Well done\n")
flag2 = r.recvline()
log.success(f"flag2: {flag2.decode()}")

# 3: DES Weak key
r.sendlineafter(b"> choice: ", b"3")
r.sendlineafter(b"> name: ", b"a")
r.sendlineafter(b"> algo: ", b"DES")
r.sendlineafter(b"> mode: ", b"ECB")
weak_key = b"\x01\x01\x01\x01\x01\x01\x01\x01"
def crc128(data, poly=0x883ddfe55bba9af41f47bd6e0b0d8f8f):
    crc = (1 > 1) ^ (poly & -(crc & 1))

    return crc ^ ((1  hex msg (at least 16 bytes): ", inv.hex().encode())
r.recvuntil(b"What a miracle!\n")
flag3 = r.recvline()
log.success(f"flag3: {flag3.decode()}")
```

### analysis: 置换魔群

RSA, DH 的部分略过，使用 SageMath，题目说什么，你就怎么写即可。 最后一个部分，想要还原出比阶还大的操作次数的话，只需要搞点阶的 LCM 超过题目给的上界的群元素来就可以了。 容易发现这个群上的轮换的组合的阶就是这些轮换本身的长度的 LCM，这可以很容易的对应回求 LCM 最大的整数划分方案上，这个最大值是 Landau's function。它可以很容易的通过打个牌的方式算出来，计算过程中顺便可以维护出对应的划分方案。 不熟悉的朋友们也可以通过搜索 Landau's function，多读几篇纸的方法学习一下。 这个题目需要的是 两个 这样的组合，LCM 起来最大，这可以给原来的打牌做法加一维，f[a][b] 维护和分别为 a, b 的，用到的素数交集为空的答案，注意到转移的时候是把每个素数的 k = 1, 2, ... 次加进去，做这样的改动之后转移依然能做。 构造回方案的时候需要结果是个偶置换，只有在方案里存在阶为 $$ 2^p $$ 的轮换的时候会违背这一点，可以通过把其中一个 2 拆出来解决（整体的阶也会降为原来的二分之一，但稍后我们会发现这对本题不重要）。

```python
import pickle
import tqdm

PRIMEZ = [3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113, 127, 131, 137, 139, 149, 151, 157, 163, 167, 173, 179, 181, 191, 193, 197, 199, 211, 223, 227, 229, 233, 239, 241, 251, 257, 263, 269, 271, 277, 281, 283, 293, 307, 311, 313, 317, 331, 337, 347, 349, 353, 359, 367, 373, 379, 383, 389, 397, 401, 409, 419, 421, 431, 433, 439, 443, 449, 457, 461, 463, 467, 479, 487, 491, 499, 503, 509, 521, 523, 541, 547, 557, 563, 569]

def dp(maxn):
    g = [[1] * (maxn + 1) for _ in range(maxn + 1)]
    ans = [[[] for _ in range(maxn + 1)] for _ in range(maxn + 1)]
    for p in tqdm.tqdm(PRIMEZ):
        for n1 in range(maxn, p-1, -1):
            for n2 in range(maxn, p-1, -1):
                cnt = 1
                f = p
                while f  g[n1][n2]:
                        g[n1][n2] = f * g[n1-f][n2]
                        ans[n1][n2] = ans[n1-f][n2] + [(1, p, cnt)]
                    if f  g[n1][n2]:
                        g[n1][n2] = f * g[n1][n2-f]
                        ans[n1][n2] = ans[n1][n2-f] + [(2, p, cnt)]
                    f *= p
                    cnt += 1
    return g, ans

MAXN = 2000
g, ans = dp(MAXN)
# print(g[1654][1654])

g = [g[i][i] for i in range(MAXN+1)]
ans = [ans[i][i] for i in range(MAXN+1)]
with open("precomp.pkl", "wb") as fp:
    pickle.dump((g, ans), fp)
```

### analysis: 置换魔群 (command 2)

RSA, DH 的部分略过，使用 SageMath，题目说什么，你就怎么写即可。 最后一个部分，想要还原出比阶还大的操作次数的话，只需要搞点阶的 LCM 超过题目给的上界的群元素来就可以了。 容易发现这个群上的轮换的组合的阶就是这些轮换本身的长度的 LCM，这可以很容易的对应回求 LCM 最大的整数划分方案上，这个最大值是 Landau's function。它可以很容易的通过打个牌的方式算出来，计算过程中顺便可以维护出对应的划分方案。 不熟悉的朋友们也可以通过搜索 Landau's function，多读几篇纸的方法学习一下。 这个题目需要的是 两个 这样的组合，LCM 起来最大，这可以给原来的打牌做法加一维，f[a][b] 维护和分别为 a, b 的，用到的素数交集为空的答案，注意到转移的时候是把每个素数的 k = 1, 2, ... 次加进去，做这样的改动之后转移依然能做。 构造回方案的时候需要结果是个偶置换，只有在方案里存在阶为 $$ 2^p $$ 的轮换的时候会违背这一点，可以通过把其中一个 2 拆出来解决（整体的阶也会降为原来的二分之一，但稍后我们会发现这对本题不重要）。

```python
from pwn import *
import pickle
from IPython import embed
import ast

with open("precomp.pkl", "rb") as fp:
    maxlcm, ans = pickle.load(fp)

def build_on_An(l, n):
    l = l
    remain = n - sum(l)
    oddity = 0
    for v in l:
        oddity ^= ((v % 2) ^ 1)
    if oddity == 1:
        assert remain >= 2, f"bad answer for {n=}: {l}"
        l.append(2)
        remain -= 2
        oddity = 0
    for i in range(remain):
        l.append(1)
    permu = []
    last = 1
    for v in l:
        c = list(range(last, last+v))
        permu.extend(c[1:] + c[:1])
        last += v
    return permu

def split_answer(n):
    ls = [[], []]
    for who, p, cnt in ans[n-2]:
        ls[who-1].extend([p ** cnt])
    return ls

r = remote("{target_ip}", 10114)
r.sendlineafter(b"Please input your token: ", read("../token").strip())
r.sendlineafter(b"> your choice: ", b"3")

for _ in range(15):
    print(f"Round {_}")
    r.recvuntil(b"n = ")
    n = int(r.recvuntil("\n", drop=True))
    r.recvuntil(b"The upper bound for my private key is ")
    pri_bound = ast.literal_eval(r.recvline().strip().decode())
    An = AlternatingGroup(n)
    assert maxlcm[n-2] >= pri_bound
    l1, l2 = split_answer(n)
    p1, p2 = build_on_An(l1, n), build_on_An(l2, n)
    g1, g2 = An(Permutation(p1)), An(Permutation(p2))
    r.sendlineafter(b"> your generator 0 (a list): ", str(list(g1.tuple())).encode())
    r.recvuntil(b"The public key 0 : ")
    pk1 = ast.literal_eval(r.recvline().strip().decode())
    r.sendlineafter(b"> your generator 1 (a list): ", str(list(g2.tuple())).encode())
    r.recvuntil(b"The public key 1 : ")
    pk2 = ast.literal_eval(r.recvline().strip().decode())
    s1 = discrete_log(An(pk1), g1)
    s2 = discrete_log(An(pk2), g2)
    secret = <REDACTED_SECRET>, s2, g1.order(), g2.order())
    r.sendlineafter(b"Prove that you own the secret:", str(secret).encode())

r.interactive()
```

### analysis: 你先别急

题目逻辑就略过不提了，感兴趣的可以看其他人的 writeup。这里仅写一下一个需要写 0 行代码，花费 0 秒，训练 0 个模型，还不用去网上找验证码识别 API 的分类方法： 注意到只需要区分全数字的全字母的验证码就行了。 我们随便找一个 OCR 库，比如 Tesseract，虽然它做的非常垃圾（尤其是对验证码这种故意扭曲的东西），不过测一下可以注意到它还是很难对着全字母输出2个及以上的数字的，同样地对于数字也很难两个数字都认不出来。 答案是固定的，多跑几次就可以降噪了。 所以这样即可： 顺便吐槽一句出题人用了 SQLite，LIKE 默认是不区分大小写的，翻了一会儿车。

```python
from pytesseract import image_to_string

def check(img):
    text = image_to_string(img, config='--psm 13')
    cnt = 0
    for c in text:
        if c in string.digits:
            cnt += 1
    return cnt > 1

def denoised_check(prefix):
    res = 0
    for i in range(5):
        img = gen(f\"SELECT flag FROM flag WHERE flag LIKE '{prefix}%' LIMIT 1\")
        res += int(check(img))
    return res >= 3
```

### analysis: 链上记忆大师

讲讲弯路，Part 2, 写一个傻乎乎的循环根据数值消耗 gas 的话耗的实在太多了，链上估计跑不了（当然，我是写完才发现题目是 eth_call 的，不存在这个问题……）。 考虑用循环消耗 >= 51 的 gas，算一个 jump offset 跳到一堆 jumpdest-slide 中间，这样可以构造出近乎精确的 “多消耗 n gas” 的程序，当然实际上还得考虑 n 的字节表示里面如果有 00，那么 call data 里有 00，那么 gas 会差一点这种事情……不过随机到有 00 的 n 的概率不大。10 次测试都随不到的概率有足足 92.5%，可以忽略这个问题。 用 solc --asm 编译以下合约： 再手改输出的汇编，加入： 然后用 debug_traceCall 看下执行的时候跑到对应位置剩余 gas 是多少，填入对应的值在 0x41414141 的位置即可。这样即使 n=65535 执行起来也就耗个十来万 gas。

Documented artifact:
// SPDX-License-Identifier: UNLICENSED

pragma solidity =0.8.17;

interface MemoryMaster {
    function memorize(uint16 n) external;
    function recall() external view returns (uint16);
}

contract Solve2 is MemoryMaster {
    // This will be reverted... Use remaining gas to save "state"?
    function memorize(uint16 n) external {
        unchecked {
            assembly {
                let v := div(n, 51)
                for {let i := 0} lt(i, v) {i := add(i, 1)} {
                }
                let t := mod(n, 51)
                mstore(0x10000, t)
            }
        }
    }
    function recall() external view returns (uint16) {
        unchecked {
            return uint16((0x41414141 - (gasleft()+140)*64/63));
        }
    }
}

### analysis: 链上记忆大师 (command 2)

讲讲弯路，Part 2, 写一个傻乎乎的循环根据数值消耗 gas 的话耗的实在太多了，链上估计跑不了（当然，我是写完才发现题目是 eth_call 的，不存在这个问题……）。 考虑用循环消耗 >= 51 的 gas，算一个 jump offset 跳到一堆 jumpdest-slide 中间，这样可以构造出近乎精确的 “多消耗 n gas” 的程序，当然实际上还得考虑 n 的字节表示里面如果有 00，那么 call data 里有 00，那么 gas 会差一点这种事情……不过随机到有 00 的 n 的概率不大。10 次测试都随不到的概率有足足 92.5%，可以忽略这个问题。 用 solc --asm 编译以下合约： 再手改输出的汇编，加入： 然后用 debug_traceCall 看下执行的时候跑到对应位置剩余 gas 是多少，填入对应的值在 0x41414141 的位置即可。这样即使 n=65535 执行起来也就耗个十来万 gas。

Documented artifact:
tag_16:
        /* "solve2-tpl.sol":433:445  {let i := 0} */
      pop
        /* "solve2-tpl.sol":524:526  51 */
      0x33
        /* "solve2-tpl.sol":521:522  n */
      dup3
        /* "solve2-tpl.sol":517:527  mod(n, 51) */
      mod
        /* "solve2-tpl.sol":560:561  t */
      dup1
        /* "solve2-tpl.sol":551:558  0x10000 */
      omg
      sub
      jump
      jumpdest
      jumpdest
      jumpdest
	  /* ... */
	  /* 省略一堆 jumpdest，爱塞多少塞多少，反正多于 51 个就可以 */
      /* ... */
      jumpdest
      jumpdest
      jumpdest
    omg:
      jumpdest
        /* "solve2-tpl.sol":375:576  {... */
      pop
      pop

## Source

- Repository: `USTC-Hackergame/hackergame2022-writeups`
- Path: `players/nbnbnb/README.md`
- Commit: `8dd02cd4a1e1208d9e6e2c2c84953ef85845af07`
- URL: https://github.com/USTC-Hackergame/hackergame2022-writeups/blob/8dd02cd4a1e1208d9e6e2c2c84953ef85845af07/players/nbnbnb/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
