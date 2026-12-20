# 鹿目&ensp;圆

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CA6E51E706230C86`
> Repository: USTC-Hackergame/hackergame2021-writeups
> Original path: players/鹿目&ensp;圆/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2021-writeups/blob/080dd9779d857ac1f1483688c8b1892b038f6da2/players/鹿目&ensp;圆/README.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Unknown
**Difficulty:** 

## Description

用十六进制编辑器，例如 okteta。 这题的难点在于将十六进制数正确地输入编辑器，我就输错了很多次

## Concept

用十六进制编辑器，例如 okteta。 这题的难点在于将十六进制数正确地输入编辑器，我就输错了很多次

## Objective

Reproduce the documented solution for 鹿目&ensp;圆 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 3. 去吧！追寻自由的电波
- 8. FLAG 助力大红包
- (1) 轻度失忆
- 10. 图之上的信息

## Tools

python, file, x64dbg, uncompyle6

## Phases

### analysis: 3. 去吧！追寻自由的电波

一开始什么都听不出来，注意到题目中说 录音的速度有所改变 但是一般的慢放不行，需要修改采样率 然而还是听不懂，再查 使用了无线电中惯用的方法来区分字符串中读音相近的字母， 这是 字母解释法。

Documented artifact:
ans = Audio[AudioData[audio][[1]], SampleRate -> AudioSampleRate@audio / 2];

### flag_recovery: 8. FLAG 助力大红包

点击助力按钮时，发送 POST 请求，请求内容包括 IP，直接修改此处的 IP 只会修改前端 IP，会提示 “前后端 IP 地址不匹配”。 搜索“后端 IP”，找到了 http 请求头部的 client_ip 是如何获取的？ ，其中提到 X-Forwarded-For 这个请求头。不过向目标网站发送的请求中并没有这个请求头。 而 伪造 HTTP 请求 IP 地址 中说可以追加这个请求头。经测试，增加 X-Forwarded-For 可以修改后端 ip，于是编写代码

```python
import requests
import time

url = 'http://{target_ip}:10888/invite/ec5a0b15-34af-4b79-a181-5635e416af80'

for i in range(256):
    ip = str(i) + '.' + str(i) + '.' + str(i) + '.' + str(i)
    print(ip)
    data = {'ip': ip}
    headers = {'x-forwarded-for': ip}
    requests.post(url, data, headers=headers)
    time.sleep(1)
```

### analysis: (1) 轻度失忆

经过尝试，printf 不能用，而 putchar 可以使用。主要代码如下，完整程序见 9.cpp 官方题解里说可以直接 putchar 字符

```c
#include 
int main() {
    int z = 0, c1, c4, c16, c96, H, e, l, o, comma, space, w, r, d, exclamation;
    c1 = !z;
    c4 = c1 + c1 + c1 + c1;
    c16 = c4 + c4 + c4 + c4;
    c96 = c16 + c16 + c16 + c16 + c16 + c16;

    H = c16 + c16 + c16 + c16 + c4 + c4;    // 72
    e = c96 + c4 + c1;                      // 101
    
    putchar(H);
    putchar(e);
    
    return z;
}
```

### analysis: 10. 图之上的信息

发现登录时 POST 请求了 graphql 文件 在了解 GraphQL 的语法，一开始以为和 SQL 注入有关，用“sql注入 graphql” 查到了 渗透测试之 graphQL 其中提到了内省查询 schema。发送下面的 POST 请求可以查询到结构信息 响应内容中 GUser 有 privateEmail 字段，因此发送以下请求即可。

**Expected:** {"query":"query IntrospectionQuery { __schema { queryType { name } mutationType { name } subscriptionType { name } types { ...FullType } directives { name description locations args { ...InputValue } } } } fragment FullType on __Type { kind name description fields(includeDeprecated: true) { name description args { ...InputValue } type { ...TypeRef } isDeprecated deprecationReason } inputFields { ...InputValue } interfaces { ...TypeRef } enumValues(includeDeprecated: true) { name description isDeprecated deprecationReason } possibleTypes { ...TypeRef } } fragment InputValue on __InputValue { name description type { ...TypeRef } defaultValue } fragment TypeRef on __Type { kind name ofType { kind name ofType { kind name ofType { kind name ofType { kind name ofType { kind name ofType { kind name ofType { kind name } } } } } } } }"}
...
{"query":"<REDACTED_FLAG>}"}

### analysis: 11. Easy RSA

完整代码见 11.wl 11.py 首先计算 p 。x 与 y 都是素数，可以使用 威尔逊定理 $(p-1)! \equiv -1 \pmod{p}$ 注意是与 -1 同余，我一开始记成 1 了 再计算 q。$prevQ^e \equiv valueQ \pmod{n}$，而 $n= \prod value_i$，故 $prevQ^e \equiv valueQ \<REDACTED_FLAG>$ 然后参考 RSA 介绍 求出原数字 最后用以下 python 代码写 flag 文件

Documented artifact:
(* 已知 e, x, y, valueLast, valueQ, c *)
product = Fold[Mod[#1 #2, x] &, Range[y + 1, x - 1]];
inverse = PowerMod[-product, -1, x];
p = NextPrime@inverse;

### analysis: 11. Easy RSA (command 2)

完整代码见 11.wl 11.py 首先计算 p 。x 与 y 都是素数，可以使用 威尔逊定理 $(p-1)! \equiv -1 \pmod{p}$ 注意是与 -1 同余，我一开始记成 1 了 再计算 q。$prevQ^e \equiv valueQ \pmod{n}$，而 $n= \prod value_i$，故 $prevQ^e \equiv valueQ \<REDACTED_FLAG>$ 然后参考 RSA 介绍 求出原数字 最后用以下 python 代码写 flag 文件

Documented artifact:
value = Table[NextPrime[valueLast, i], {i, -9, 0}];
n = Times @@ value;
prevQModValue = Table[Echo@PowerMod[Mod[valueQ, v], 1/e, v], {v, value}];
prevQ = ChineseRemainder[prevQModValue, value];
q = NextPrime@prevQ;

### analysis: 11. Easy RSA (command 3)

完整代码见 11.wl 11.py 首先计算 p 。x 与 y 都是素数，可以使用 威尔逊定理 $(p-1)! \equiv -1 \pmod{p}$ 注意是与 -1 同余，我一开始记成 1 了 再计算 q。$prevQ^e \equiv valueQ \pmod{n}$，而 $n= \prod value_i$，故 $prevQ^e \equiv valueQ \<REDACTED_FLAG>$ 然后参考 RSA 介绍 求出原数字 最后用以下 python 代码写 flag 文件

Documented artifact:
phiN = (p - 1) (q - 1);
d = PowerMod[e, -1, phiN];
m = PowerMod[c, d, p q]

### analysis: (2) LEVEL 1

需要 73 个物品 0，而最多限制 72 行。只能使用 如果手上的物品大于等于 n 向上跳转 m 行 这条语句。 观察示例程序执行记录发现该语句是说代码跳 m 行，而不是说机器人移动多少步

Documented artifact:
向右 1 步
拿起 73 个物品
向左 1 步
向下 1 步
放下 1 个物品
如果手上的物品大于等于 1 向上跳转 1 行

### analysis: (1) LEVEL 0

完整代码见 14.wl 从网页的 js 文件中获得 target 矩阵 我一开始使用了较为复杂的方法（自行编程把变量减少到 24，因为对于这么多含 Mod 的方程，FindInstance 无法解出），后来发现加选项 Modulus -> 256 就可以了。 然后使用 pyautogui 控制鼠标进行点击

Documented artifact:
g[x_, y_] := 3 t[x, y] + 2 (t[x - 1, y] + t[x, y - 1] + t[x + 1, y] + t[x, y + 1]) + 
    t[x - 2, y] + t[x, y - 2] + t[x + 2, y] + t[x, y + 2]
t[x_, y_] := If[1  256]

### analysis: 17. Micro World

exe 这么大，怀疑是 python，用 IDA 查找字符串证实了这一点 使用 pyinstxtractor 可以获得 pyc 文件 用 uncompyle6 可以将 pyc 文件转换为 python 源代码，但运行时只有一个点。查阅资料后发现这是 代码混淆，pyc 中存在一些跳转指令；里面还指出可以用 dis.dis（更推荐使用 pydisasm）将 pyc 翻译成指令码。 题目描述是 粒子初始化为 flag，程序记录了一段时间之后的运动情况 观察大部分正确的 python 代码，发生的应该不是非弹性碰撞（没有出现 0.9 之类的数字）。经测试，直接修改 fps 不会影响到运动状态，所以只能把各点的速度反向。 一开始想在较高层面（指令码）修改。将指令码转成 pyc 的工具有 xasm，但这个工具无法处理列表赋值的情况。所以只能修改 pyc 字节码。 在 py 文件中修改一些数字的符号，用 python3 -m 生成 pyc 文件。发现对于正数， pyc 中某个字节由 3B 变为 FB ；而对于负数，由 FB 变为 3B。 编写 trans.py ，主要逻辑如下，把中间间隔 8 个字符

```python
for i in range(len(data)):
    if data[i] in [0x3F, 0xBF] and data[i + 9] in [0x3F, 0xBF] and hold[i]:
        hold[i] = False
        hold[i + 9] = False

for i in range(len(data)):
    if hold[i]:
        ansData.append(data[i])
    else:
        ansData.append(0x3F + 0xBF - data[i])
```

### analysis: 23. 马赛克

完整代码见 23.wl 将二维码的每个模糊的格子视为一个变量。按每个马赛克方块的灰度值列方程 对于每一个方程，将每个变量在 0, 1 范围内枚举。若有多个解，取每个解中值都相同的变量 经试验，单纯地只取有单个解的方程的解，不能做出此题 将每次确定的解代入方程，进行迭代计算。 虽然还剩余一部分没有解出，但在此 QR 码的容错范围内。

Documented artifact:
eqns[1] = Simplify@Flatten@Floor[Flatten[expectValue], 1/255] == 
  Flatten@mosaicValue // Thread

**Expected:** inferSolve[eqn_] := Module[{vars = Cases[eqn, t[a_, b_], Infinity], possible}, 
  possible = #1 & @@@ Select[#[[2]] &]@Table[values -> eqn /. Thread[vars -> values],
    {values, Tuples[{0, 1}, Length@vars]}];
  First /@ Select[AssociationThread[vars -> Transpose@possible], Equal @@ # &] // Normal]

### analysis: 23. 马赛克 (command 2)

完整代码见 23.wl 将二维码的每个模糊的格子视为一个变量。按每个马赛克方块的灰度值列方程 对于每一个方程，将每个变量在 0, 1 范围内枚举。若有多个解，取每个解中值都相同的变量 经试验，单纯地只取有单个解的方程的解，不能做出此题 将每次确定的解代入方程，进行迭代计算。 虽然还剩余一部分没有解出，但在此 QR 码的容错范围内。

Documented artifact:
Table[ans[i] = inferSolve /@ eqns[i] // Flatten // Union; 
  eqns[i + 1] = eqns[i] /. Union@Flatten@ans[i] /. True -> Nothing, {i, 10}];

**Expected:** inferSolve[eqn_] := Module[{vars = Cases[eqn, t[a_, b_], Infinity], possible}, 
  possible = #1 & @@@ Select[#[[2]] &]@Table[values -> eqn /. Thread[vars -> values],
    {values, Tuples[{0, 1}, Length@vars]}];
  First /@ Select[AssociationThread[vars -> Transpose@possible], Equal @@ # &] // Normal]

## Source

- Repository: `USTC-Hackergame/hackergame2021-writeups`
- Path: `players/鹿目&ensp;圆/README.md`
- Commit: `080dd9779d857ac1f1483688c8b1892b038f6da2`
- URL: https://github.com/USTC-Hackergame/hackergame2021-writeups/blob/080dd9779d857ac1f1483688c8b1892b038f6da2/players/鹿目&ensp;圆/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
