# MoeCTF

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-08F5D67AC5A1A627`
> Repository: XDSEC/MoeCTF_2025
> Original path: official_writeups/Reverse/reverse_writeup_official.pdf
> Source: https://github.com/XDSEC/MoeCTF_2025/blob/da9e708029f4666da270064c5776ddd29c61dd6f/official_writeups/Reverse/reverse_writeup_official.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** MoeCTF 2025
**Difficulty:** 

## Description

Public moectf 2025 write-up for MoeCTF.

## Concept

Reproduce the documented solution for MoeCTF and recover the flag.

## Objective

Reproduce the documented solution for MoeCTF and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- T)
- .
- 题解：
- ，广度优先搜索

## Tools

python, strings, ida, jadx, z3

## Phases

### analysis: T)

最后一个字符是换行符 从后往前解密 打印 （不包含换行）

**Expected:** fgets()
...
1
#include 
2
3
int
main
() {
4
unsigned
char
b
[]
=
{
5
0x23
,
0x2b
,
0x27
,
0x36
,
0x33
,
0x3c
,
0x03
,
0x48
,
6
0x64
,
0x0b
,
0x1d
,
0x76
,
0x7b
,
0x10
,
0x0b
,
0x3a
,
7
0x3f
,
0x65
,
0x76
,
0x29
,
0x15
,
0x37
,
0x1c
,
0x0a
,
8
0x08
,
0x21
,
0x3e
,
0x3c
,
0x3d
,
0x16
,
0x0b
,
0x24
,
9
0x29
,
0x24
,
0x56
10
};
11
12
unsigned
char
flag
[
36
]
=
{
0
};
13
...
14
//
'\n'
15
flag
[
35
]
=
'\n'
;
16
...
17
//
18
for
(
int
i
=
34
;
i
>=
0
;
i
--
) {
19
flag
[
i
]
=
b
[
i
]
^
0x21
^
flag
[
i
+
1
];
20
}
21
...
22
//
flag
23
printf
(
"Flag: %.35s\n"
,
flag
);
24
25
return
0
;
26
}
27
//<REDACTED_FLAG>

### analysis: .

检查是否有解 无解 获取第一个解 找到一个解：

```python
1
from
z3
import
*
2
3
N
=
34
4
5
solver
=
Solver
()
6
7
a
=
[
45488
,
22136
,
32754
,
41778
,
41192
,
13900
,
11220
,
51454
,
19068
,
24
,
11236
,
16708
,
15270
,
48780
,
36734
,
13816
,
25002
,
11082
,
26664
,
45982
,
46402
,
13292
,
51160
,
17548
,
37648
,
3482
4
,
44500
,
15554
,
1942
,
51520
,
20018
,
20014
,
37450
,
23388
]
8
s
=
[
BitVec
(
f's_
{
i
}
'
,
32
)
for
i
in
range
(
N
)]
9
10
for
i
in
range
(
N
):
11
solver
.
add
(
And
(
s
[
i
]
>=
32
,
s
[
i
]

0
):
17
b
[
i
]
^=
b
[
i
-
1
]
^
0x114514
18
b
[
i
]
%=
0xcafe
19
solver
.
add
(
b
[
i
]
==
a
[
i
])
20
```

**Expected:** 21
#
22
if
solver
.
check
()
!=
sat
:
...
23
print
(
"
"
)
24
else
:
...
25
#
26
while
(
solver
.
check
()
==
sat
):
27
model1
=
solver
.
model
()
...
28
print
(
"
"
)
29
sol1
=
[
model1
[
s
[
i
]].
as_long
()
for
i
in
range
(
N
)]
30
print
(
''
.
join
([
chr
(
c
)
for
c
in
sol1
]))
31
32
solver
.
add
(
Or
([
s
[
i
]
!=
model1
[
s
[
i
]]
for
i
in
range
(
N
)]))

### analysis: 题解：

示例 解密后的文本

**Expected:** 1
def
caesar_cipher_decrypt
(
text
,
shift
):
2
result
=
[]
3
4
for
char
in
text
:
5
if
char
.
isalpha
():
6
if
char
.
islower
():
7
new_char
=
chr
((
ord
(
char
)
-
ord
(
'a'
)
-
shift
)
%
26
+
ord
(
'a'
))
8
elif
char
.
isupper
():
9
new_char
=
chr
((
ord
(
char
)
-
ord
(
'A'
)
-
shift
)
%
26
+
ord
(
'A'
))
10
result
.
append
(
new_char
)
11
else
:
12
result
.
append
(
char
)
13
14
return
''
.
join
(
result
)
15
...
16
#
17
ciphertext
=
"<REDACTED_FLAG>"
18
shift
=
114514
19
20
decrypted_text
=
caesar_cipher_decrypt
(
ciphertext
,
shift
)
...
21
print
(
f"
:
{
decrypted_text
}
"
)
22
#<REDACTED_FLAG>

### analysis: ，广度优先搜索

迷宫数据 初始化参数 求解 方向映射 逆序添加方向以保持探索顺序 执行并输出结果

```python
67
# DFS
68
def
solve
():
69
stack
=
[(
start
[
0
],
start
[
1
],
""
)]
```

**Expected:** 1
#
2
binaryMap
=
[
3
"11111111111111111111111111111111111111111111111111111111"
,
4
"10100000000000000010000011011101011111111101011100000111"
,
5
"10111010111111111010111011000001000001000001000101110111"
,
6
"10000010000010000010001011011111111101110111011101110111"
,
7
"10111111111011101110111011010000000000010100010001110111"
,
8
"10100000001000101000100011010101111111011101110101110111"
,
9
"10101011111110111011101011010101000001000000010101110111"
,
10
"10101010000010100000101011110101110101111101111111110111"
,
11
"10111010111010101111101011100101000100000101000101110111"
,
12
"10000010001010001000001011001111011111010101011101110111"
,
13
"11111011101011111011111111101000100000101100101001110111"
,
14
"10001010001000100010000010001010011000100010010011000001"
,
15
"10111010111110101010111011011001011111010101011101011101"
,
16
"10001010001000001010001011000101000100000101000101011101"
,
17
"11101011101111111011101011110101110111111101110101011101"
,
18
"10001000101000001010001
...
33
"10100000001000101000100011110111011101111101100001011101"
,
34
"10101011111110111011101011110001000101111101100001011101"
,
35
"10101010000010100000101011111101011101111101100001011101"
,
36

## Source

- Repository: `XDSEC/MoeCTF_2025`
- Path: `official_writeups/Reverse/reverse_writeup_official.pdf`
- Commit: `da9e708029f4666da270064c5776ddd29c61dd6f`
- URL: https://github.com/XDSEC/MoeCTF_2025/blob/da9e708029f4666da270064c5776ddd29c61dd6f/official_writeups/Reverse/reverse_writeup_official.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
