# 哈希三碰撞

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-43CB907D66B69929`
> Repository: USTC-Hackergame/hackergame2024-writeups
> Original path: official/哈希三碰撞/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/official/哈希三碰撞/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Unknown
**Difficulty:** 

## Description

题目分类：binary 题目分值：三碰撞之一（150）+ 三碰撞之二（250）+ 三碰撞之三（300） 以下内容包含 AI 辅助创作 「太奇怪了！」小 Z 盯着显示器愁眉不展。 作为一名密码学家，小 Z 一直为自己能轻松找出哈希碰撞而自豪。毕竟在密码学的江湖中，找到两个不同的字符串却产生相同的哈希值，这种本事可不是人人都有的。 但今天，小 Z 遇到了一个前所未有的挑战。 「找到两个碰撞就像找到双胞胎，」小 Z 自言自语，「可是现在，我需要找到三胞胎？！」 是的，在这个平行宇宙中，仅仅找到两个碰撞已经不够刺激了。作为一名合格的哈希碰撞猎人，你必须找到三个不同的字符串，它们在经过哈希计算后会产生相同的值。 「双胞胎在自然界尚且常见，三胞胎可就是凤毛麟角了。」小 Z 叹了口气。 你能帮助小 Z 找到这个传说中的三碰撞吗？ 「在密码学的世界里，两个是巧合，三个才是艺术。」 AI 辅助创作部分结束 下载题目文件 你可以通过 nc {target_ip} 10096 来连接，或者点击下面的「打开/下载题目」按钮通过网页终端与远程交互。 如果你不知道 nc 是什么，或者在使用上面的命令时遇到了困难，可以参考我们编写的 萌新入门手册：如何使用 nc/ncat？ 打开/下载题目

## Concept

题目分类：binary 题目分值：三碰撞之一（150）+ 三碰撞之二（250）+ 三碰撞之三（300） 以下内容包含 AI 辅助创作 「太奇怪了！」小 Z 盯着显示器愁眉不展。 作为一名密码学家，小 Z 一直为自己能轻松找出哈希碰撞而自豪。毕竟在密码学的江湖中，找到两个不同的字符串却产生相同的哈希值，这种本事可不是人人都有的。 但今天，小 Z 遇到了一个前所未有的挑战。 「找到两个碰撞就像找到双胞胎，」小 Z 自言自语，「可是现在，我需要找到三胞胎？！」 是的，在这个平行宇宙中，仅仅找到两个碰撞已经不够刺激了。作为一名合格的哈希碰撞猎人，你必须找到三个不同的字符串，它们在经过哈希计算后会产生相同的值。 「双胞胎在自然界尚且常见，三胞胎可就是凤毛麟角了。」小 Z 叹了口气。 你能帮助小 Z 找到这个传说中的三碰撞吗？ 「在密码学的世界里，两个是巧合，三个才是艺术。」 AI 辅助创作部分结束 下载题目文件 你可以通过 nc {target_ip} 10096 来连接，或者点击下面的「打开/下载题目」按钮通过网页终端与远程交互。 如果你不知道 nc 是什么，或者在使用上面的命令时遇到了困难，可以参考我们编写的 萌新入门手册：如何使用 nc/ncat？ 打开/下载题目

## Objective

Reproduce the documented solution for 哈希三碰撞 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 三碰撞之二
- 三碰撞之二 (command 2)
- 三碰撞之二 (command 3)
- 三碰撞之三

## Tools

netcat, python, file, ghidra, ida

## Phases

### analysis: 三碰撞之二

这一小问逆向出来的逻辑写成 Python 代码大概如下（简化版，不完全等价）： 如果觉得逆向非常头疼怎么办？当然是直接让神奇的 AI 帮我们代劳啦！请参见把反编译结果转换成 Python 代码的 AI 聊天记录 2 也就是说，把一个 SHA-256 哈希作为起始点，分别沿着两条路径进行 100 次迭代的哈希运算，每次哈希之前加上用户输入的前缀和后缀。在计算完成后，起始点哈希和最后两个哈希的后 8 字节必须完全相同。 这里如果进行穷举的话，计算量是非常大的。（对于非预期解，理想情况下可以通过一些方法把穷举量降低到 2^44 左右，用 GPU 几个小时应该能跑出来。） 我们知道比特币等区块链使用的工作量证明算法就是两次 SHA-256，所以我们可以从区块链上寻找答案。 随便拿来一个比特币的区块哈希，比如： 我们可以发现其前 9 个字节都是 0。去搜索一下比特币的区块哈希是如何计算的可以发现，其实这个区块哈希的字节序跟我们平时见到的 SHA-256 是相反的，所以这 9 个 0 字节实际上就是在最后，满足题目的要求。 比特币的区块头结构是 80 字节，其中包含上一个区块的哈希、当前区块的时间

```python
import hashlib

def sha256(s):
    return hashlib.sha256(s).digest()

base = sha256(bytes.fromhex(input()))
s1 = base
s2 = base

for i in range(100):
    salt1 = bytes.fromhex(input())
    salt2 = bytes.fromhex(input())
    salt3 = bytes.fromhex(input())
    salt4 = bytes.fromhex(input())
    assert len(salt1) <= 1000
    assert len(salt2) <= 1000
    assert len(salt1) == len(salt3)
    assert len(salt2) == len(salt4)
    s1 = sha256(salt1 + s1 + salt2)
    s2 = sha256(salt3 + s2 + salt4)
    assert s1 != s2

assert s1[-8:] == s2[-8:] == base[-8:]
print(open('flag2').read())
```

**Expected:** 00000000000000000002043e95964c355bb333c071cfca0d74a5ae6ed59000df

### analysis: 三碰撞之二 (command 2)

这一小问逆向出来的逻辑写成 Python 代码大概如下（简化版，不完全等价）： 如果觉得逆向非常头疼怎么办？当然是直接让神奇的 AI 帮我们代劳啦！请参见把反编译结果转换成 Python 代码的 AI 聊天记录 2 也就是说，把一个 SHA-256 哈希作为起始点，分别沿着两条路径进行 100 次迭代的哈希运算，每次哈希之前加上用户输入的前缀和后缀。在计算完成后，起始点哈希和最后两个哈希的后 8 字节必须完全相同。 这里如果进行穷举的话，计算量是非常大的。（对于非预期解，理想情况下可以通过一些方法把穷举量降低到 2^44 左右，用 GPU 几个小时应该能跑出来。） 我们知道比特币等区块链使用的工作量证明算法就是两次 SHA-256，所以我们可以从区块链上寻找答案。 随便拿来一个比特币的区块哈希，比如： 我们可以发现其前 9 个字节都是 0。去搜索一下比特币的区块哈希是如何计算的可以发现，其实这个区块哈希的字节序跟我们平时见到的 SHA-256 是相反的，所以这 9 个 0 字节实际上就是在最后，满足题目的要求。 比特币的区块头结构是 80 字节，其中包含上一个区块的哈希、当前区块的时间

```python
from bitcoinrpc.authproxy import AuthServiceProxy # pip install python-bitcoinrpc

btc = AuthServiceProxy("你的 RPC 地址")

with open('btc.txt', 'w') as f:
    for b in range(478558, 478558 + 100):
        print(b)
        h = btc.getblockhash(b)
        block = btc.getblock(h, 0)
        print(f"{b} {h} {block[:160]}", file=f)
```

**Expected:** 00000000000000000002043e95964c355bb333c071cfca0d74a5ae6ed59000df

### analysis: 三碰撞之二 (command 3)

这一小问逆向出来的逻辑写成 Python 代码大概如下（简化版，不完全等价）： 如果觉得逆向非常头疼怎么办？当然是直接让神奇的 AI 帮我们代劳啦！请参见把反编译结果转换成 Python 代码的 AI 聊天记录 2 也就是说，把一个 SHA-256 哈希作为起始点，分别沿着两条路径进行 100 次迭代的哈希运算，每次哈希之前加上用户输入的前缀和后缀。在计算完成后，起始点哈希和最后两个哈希的后 8 字节必须完全相同。 这里如果进行穷举的话，计算量是非常大的。（对于非预期解，理想情况下可以通过一些方法把穷举量降低到 2^44 左右，用 GPU 几个小时应该能跑出来。） 我们知道比特币等区块链使用的工作量证明算法就是两次 SHA-256，所以我们可以从区块链上寻找答案。 随便拿来一个比特币的区块哈希，比如： 我们可以发现其前 9 个字节都是 0。去搜索一下比特币的区块哈希是如何计算的可以发现，其实这个区块哈希的字节序跟我们平时见到的 SHA-256 是相反的，所以这 9 个 0 字节实际上就是在最后，满足题目的要求。 比特币的区块头结构是 80 字节，其中包含上一个区块的哈希、当前区块的时间

```python
import hashlib

def sha256(s):
    return hashlib.sha256(s).digest()

btcdata = []
with open('btc.txt') as f:
    for line in f:
        btcdata.append(line.strip().split())

bchdata = []
with open('bch.txt') as f:
    for line in f:
        bchdata.append(line.strip().split())

init = sha256(bytes.fromhex(btcdata[0][2]))
print(init.hex())

for i in range(50):
    print(bytes.fromhex(btcdata[i + 1][2])[:4].hex())
    print(bytes.fromhex(btcdata[i + 1][2])[4+32:].hex())
    print(bytes.fromhex(bchdata[i + 1][2])[:4].hex())
    print(bytes.fromhex(bchdata[i + 1][2])[4+32:].hex())
    print()
    print()
    print()
    print()
```

**Expected:** 00000000000000000002043e95964c355bb333c071cfca0d74a5ae6ed59000df

### analysis: 三碰撞之三

这一小问逆向出来的逻辑写成 Python 代码大概如下（简化版，不完全等价，接上一问）： 再说一遍：如果觉得逆向非常头疼怎么办？当然是直接让神奇的 AI 帮我们代劳啦！请参见把反编译结果转换成 Python 代码的 AI 聊天记录 2 也就是说，要我们找到一个哈希，从它开始，有 100 条不同的添加前后缀然后 SHA-256 的迭代路径，都可以通向第二问中的 base（也就是分叉区块的哈希）。 这就要求我们清楚地知道区块哈希都是由什么数据如何算出来的，以及其中递归地有哪些哈希，它们又是怎么算出来的。 如果我们了解了比特币区块链上所有数据的 SHA-256 关系，并且由此建立了一个有向无环图，我们就可以轻松地在图上搜索出来 100 条路径了。 我们从区块头开始，递归地研究每个数据结构中都有哪些字段可能是 SHA-256 哈希。以下就是比特币区块链中包含的所有 SHA-256 关系（实际上每个都是两次 SHA-256）： 1. 正如第二问用到的，每个区块头部包含了上一个区块的区块头哈希。例如说，区块 478558 的头部包含了区块 478557 的区块头的哈希。这部分对应了下图中蓝色方块之

```python
magic = sha256(bytes.fromhex(input()))
paths = []
for i in range(100):
    n = int(input())
    assert 0 < n <= 100
    s = magic
    path = []
    for _ in range(n):
        salt1 = bytes.fromhex(input())
        salt2 = bytes.fromhex(input())
        assert len(salt1) <= 1000
        assert len(salt2) <= 1000
        s = sha256(salt1 + s + salt2)
        path.append((salt1, salt2))
    assert s == base
    assert path not in paths
    paths.append(path)
print(open('flag3').read())
```

### analysis: 三碰撞之三 (command 2)

这一小问逆向出来的逻辑写成 Python 代码大概如下（简化版，不完全等价，接上一问）： 再说一遍：如果觉得逆向非常头疼怎么办？当然是直接让神奇的 AI 帮我们代劳啦！请参见把反编译结果转换成 Python 代码的 AI 聊天记录 2 也就是说，要我们找到一个哈希，从它开始，有 100 条不同的添加前后缀然后 SHA-256 的迭代路径，都可以通向第二问中的 base（也就是分叉区块的哈希）。 这就要求我们清楚地知道区块哈希都是由什么数据如何算出来的，以及其中递归地有哪些哈希，它们又是怎么算出来的。 如果我们了解了比特币区块链上所有数据的 SHA-256 关系，并且由此建立了一个有向无环图，我们就可以轻松地在图上搜索出来 100 条路径了。 我们从区块头开始，递归地研究每个数据结构中都有哪些字段可能是 SHA-256 哈希。以下就是比特币区块链中包含的所有 SHA-256 关系（实际上每个都是两次 SHA-256）： 1. 正如第二问用到的，每个区块头部包含了上一个区块的区块头哈希。例如说，区块 478558 的头部包含了区块 478557 的区块头的哈希。这部分对应了下图中蓝色方块之

```python
from bitcoinrpc.authproxy import AuthServiceProxy # pip install python-bitcoinrpc
import json
import decimal

btc = AuthServiceProxy("你的 RPC 地址")

def decimal_default(obj):
    if isinstance(obj, decimal.Decimal):
        return str(obj)
    raise TypeError(f"Object of type {type(obj).__name__} is not JSON serializable")

with open('btcblock.jsonl', 'w') as f:
    for b in range(478558 - 100 + 1, 478558 + 1):
        print(b)
        block = btc.getblock(btc.getblockhash(b), 3)
        print(json.dumps(block, default=decimal_default), file=f)

with open('btcblockheader.txt', 'w') as f:
    for b in range(478558 - 100 + 1, 478558 + 1):
        print(b)
        h = btc.getblockhash(b)
        block = btc.getblock(h, 0)
        print(f"{b} {h} {block[:160]}", file=f)
```

## Source

- Repository: `USTC-Hackergame/hackergame2024-writeups`
- Path: `official/哈希三碰撞/README.md`
- Commit: `deb6fa3f906e2d0e905f5de5b12757d89f54f812`
- URL: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/official/哈希三碰撞/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
