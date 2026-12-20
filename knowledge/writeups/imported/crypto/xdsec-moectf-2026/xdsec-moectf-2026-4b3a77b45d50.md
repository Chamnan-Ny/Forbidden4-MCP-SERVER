# Docs

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7D3992EA2F010608`
> Repository: XDSEC/MoeCTF_2026
> Original path: official_writeups/crypto/MoeCTF_2026_Crypto.pdf
> Source: https://github.com/XDSEC/MoeCTF_2026/blob/2142bcfa264b78022aeb44c6eb187a6e2956c071/official_writeups/crypto/MoeCTF_2026_Crypto.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** MoeCTF 2026
**Difficulty:** 

## Description

Public moectf 2026 write-up for Docs.

## Concept

Reproduce the documented solution for Docs and recover the flag.

## Objective

Reproduce the documented solution for Docs and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- ，就可以解密。
- 故只需要简单计算
- 故只改变⼀个组的末尾即可，⼀个构造如下
- 也就是说提交下⾯两个密钥即可获得

## Tools

python, radare2, gmpy2, pycryptodome, sage

## Phases

### analysis: ，就可以解密。

代码块

**Expected:** 1
p =
170141183460469231731687303715884105727
2
g =
3
3
bob_public =
101533001028006636636416596392258549313
4
alice_private =
20260704
5
ciphertext = [
45
,
47
,
37
,
35
,
52
,
38
,
59
,
36
,
40
,
31
,
48
,
50
,
41
,
54
,
33
,
52
,
37
,
31
,
43
,
37
,
57
,
31
,
51
,
40
,
47
,
53
,
44
,
36
,
31
,
51
,
52
,
33
,
57
,
31
,
51
,
37
,
35
,
50
,
37
,
52
,
61
]
6
7
key =
pow
(bob_public,alice_private,p) %
256
8
flag =
bytes
(x ^ key
for
x
in
ciphertext)
...
9
print
(flag.decode())

### analysis: 故只需要简单计算

代码块

```python
1
from
Crypto.Util.number
import
*
2
# 93613338762656224415593014
3
m0 = bytes_to_long(
b'MoeCTF 2026'
)
4
m1 =
2
5
m2 = m0 //
2
6
print
(long_to_bytes(m1).
hex
())
7
print
(long_to_bytes(m2).
hex
())
# 02
8
9
# 26b7b2a1aa23101918191b
```

### analysis: 故只改变⼀个组的末尾即可，⼀个构造如下

代码块

**Expected:** 1
56bit: \x00\x00\x00\x00\x00\x00\x00
2
key1:
00000000
00000000
00000000
00000000
00000000
00000000
00000000
00000000
...
3
key2:
00000000
00000000
00000000
00000000
00000000
00000000
00000000
00000001

### analysis: 也就是说提交下⾯两个密钥即可获得

代码块

**Expected:** <REDACTED_FLAG>
...
1
0000000000000000
2
0000000000000001

### analysis: 这⾥放⼀个本地测试的脚本，感兴趣的话可以⾃⼰玩⼀玩

代码块

```python
1
from
pwn
import
*
2
import
time
3
4
io = process([
"python"
,
"-u"
,
"./chal.py"
])
5
io.recvuntil(
b'choice: '
)
6
name =
'4e61694c6f6e67204d6f64656c'
7
8
def
attack_one_byte
(index):
9
times = []
10
for
i
in
range
(
256
):
11
tmp =
hex
(i)[
2
:].zfill(
2
)
12
ticket = name +
', '
+ known + tmp +
'00'
* (
12
- index)
13
14
start = time.perf_counter()
15
for
_
in
range
(
70
):
16
io.sendline(
b'1'
)
```

**Expected:** 17
io.recvuntil(
b'ticket: '
)
18
io.sendline(ticket.encode())
19
io.recvuntil(
b'choice: '
)
20
end = time.perf_counter()
21
# print((end - start, tmp))
22
times.append((end - start, tmp))
23
24
times.sort(reverse=
True
)
25
return
times[
0
]
26
27
known =
''
28
for
i
in
range
(
12
):
29
tmp = attack_one_byte(i)[
1
]
30
print
(
f'
{i}
-th byte:
{tmp}
'
)
31
known += tmp
32
33
for
i
in
range
(
256
):
34
last =
hex
(i)[
2
:].zfill(
2
)
35
io.sendline(
b'1'
)
36
io.recvuntil(
b'ticket: '
)
37
io.sendline((name +
', '
+ known + last).encode())
38
tmp = io.recvline()
39
correct =
False
40
if
b'We will'
in
tmp:
41
correct =
True
42
print
(io.recvline())
# break
43
44
io.recvuntil(
b'choice: '
)

### analysis: 解题代码如下

代码块

```python
1
from
gmpy2
import
isqrt
2
from
Cryptodome.Util.number
import
*
3
4
n =
0x308244e7a7de386723c92ba62e35bc22c3ec1b93023e1551408344a4ba31c6203da849aedee0c
adf26a3442f9fd652f7d97c053a3f2c298eab6c0f0c2d0b4642a81765ddb00b690425eb212d5520
327ac2d53a22922448399fecb54fbc04dbb68fa33fee7666cb9e05278b5f5f1330b3918d3a7def5
80fcc00f6f596f16eba3b
5
c =
0x13a77e34f09b8a2291cdb397ea0e5cb9e86f691c6565b35c76e6bb6248b67db24315e22fe1dc5
321a8820320cdd9b51e3d431459aac2213948f4fbf01c4ce974428d1ed745b2c06f8aa92b22dfed
e3b7ceb59aa4eb22467129f55b60037a1a2de9b37f25fda3fe40323fccc7c8bbdd4446096b37cef
4138337ee9a04c2e3d5fd
6
e =
0x10001
7
A = (
1
<<
512
) -
1
8
a = A //
2
-
1
9
10
while
True
:
11
b2 = a * a - n
12
b = isqrt(b2)
13
if
b * b == b2:
14
break
15
16
a +=
1
17
18
p = a + b
19
q = a - b
20
assert
p * q == n
21
22
phi = (p -
1
) * (q -
1
)
23
d =
pow
(e,-
1
,phi)
24
m =
pow
(c,d,n)
```

**Expected:** 25
flag = long_to_bytes(m).decode()
26
print
(flag)

### analysis: p

代码块

**Expected:** 1
import math
2
from math import gcd
3
4
n =
1596260332405360062466289946793095460623703755405157210106617648232765046457950
1876010780067612122315010349894395035821617153081982429716234378979239633769779
5033956095043729122980145223446093469370789596788930051924690856729406280915312
2857144778601309149238921623797640869243472369896766732460592189692871773173159
1488800520224411239128106892402734198486634978989319563704879076976307439748456
7692457037829026605838339426844755060242845637868866086326626295812067164506482
1202525486283688352605593384186334854687247387705446984346833254283445221336586
8510001991952142536759384940216228753729399187149594010090304067
5
c =
4281919068424886012214413435957379635517466043647380176350221253614623990599452
4959386897580012560453200614913763557501640513267349279059722673856115528948381
4000989845026745365309746628683846088996889603221659381198494251116522814308945
7988630435810304672454147149556110542203084341901598519587611096893432307236558
9702
...
6415262001687002012972665662364940457678043829768126263211295258465202419686281
997749861180041439407866197636369525192971926660559217573713931
6
hint =
889436479028069355612445766677650161402350

### analysis: 可以看到

代码块

```python
1
from
pwn
import
*
2
3
io = remote(
'127.0.0.1'
,
51293
)
4
io.recvuntil(
b'p = '
)
5
p =
int
(io.recvline()[:-
1
].decode())
```

**Expected:** 6
y = []
7
l =
44
8
for
i
in
range
(l):
9
io.recvuntil(
b'choice: '
)
10
io.sendline(
b'1'
)
11
io.recvuntil(
b'x: '
)
12
io.sendline(
str
(i +
1
).encode())
13
y.append(
int
(io.recvline()[:-
1
].decode()))
14
15
A = matrix(Zmod(p), l, l)
16
for
i
in
range
(l):
17
A[i,
0
] =
1
18
for
j
in
range
(
1
, l):
19
A[i,j] =
pow
(i +
1
, j, p)
20
y = vector(Zmod(p), y)
21
ans = A.solve_right(y)
22
print
(
''
.join([
chr
(i >>
248
)
for
i
in
ans]))

### analysis: ，这时候只需要依次读出来即可

代码块 提交 得到 提交 即可得到

**Expected:** 1
# y =
...
256
...
y
2
y_b =
bin
(y)[
2
:].zfill(
248
)
3
tmp = [
str
(
int
(y_b[i:i +
8
],
2
))
for
i
in
range
(
0
,
len
(y_b),
8
)]
4
ans =
''
.join([i
for
i
in
tmp[::-
1
]])
5
print
(ans)
#
...
ans
...
flag

### analysis: ：

代码块

```python
1
from
Crypto.Util.number
import
long_to_bytes
2
3
M =
2
**
521
-
1
4
INIT = [
1
,
2
,
3
,
4
,
5
,
6
,
7
]
5
6
C = [[
0
]*
7
for
_
in
range
(
7
)]
7
C[
0
] = [
3
,
5
,
7
,
11
,
13
,
17
,
36
]
8
for
i
in
range
(
1
,
7
):
9
C[i][i-
1
] =
1
10
11
def
mat_mult
(A, B):
```

### analysis: ： (command 2)

代码块

```python
12
n =
len
(A)
13
return
[[
sum
(A[i][k] * B[k][j]
for
k
in
range
(n)) % M
for
j
in
range
(n)]
14
for
i
in
range
(n)]
15
16
def
mat_pow
(A, e):
17
R = [[
int
(i == j)
for
j
in
range
(
7
)]
for
i
in
range
(
7
)]
18
while
e:
19
if
e &
1
:
20
R = mat_mult(R, A)
21
A = mat_mult(A, A)
22
e >>=
1
23
return
R
24
25
def
fast_key
(n):
26
if
n <
7
:
27
return
INIT[n]
28
P = mat_pow(C, n -
6
)
29
init = [
7
,
6
,
5
,
4
,
3
,
2
,
1
]
30
return
sum
(P[
0
][j] * init[j]
for
j
in
range
(
7
)) % M
31
32
key = fast_key(
10
**
25
)
33
kb = long_to_bytes(key)
34
enc =
b'lz\xb0T\xeb\x18\xec\xcfQ\x8bv#\x17t\xf0\xc7\xdaM\x87\xf5sr\xef\xd0\xfc3.\xdc%
\xaaf\xf4\xd1\xc8\xb7\xef'
35
print
(
bytes
([x ^ y
for
x, y
in
zip
(enc, kb)]))
```

### analysis: 内置了矩阵快速幂

代码块

**Expected:** 1
Matrix
(GF(M), C) ** (n-
6
)

## Source

- Repository: `XDSEC/MoeCTF_2026`
- Path: `official_writeups/crypto/MoeCTF_2026_Crypto.pdf`
- Commit: `2142bcfa264b78022aeb44c6eb187a6e2956c071`
- URL: https://github.com/XDSEC/MoeCTF_2026/blob/2142bcfa264b78022aeb44c6eb187a6e2956c071/official_writeups/crypto/MoeCTF_2026_Crypto.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
