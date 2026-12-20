# writeup yezhiyi9670 render

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-08B64C1A15161B8D`
> Repository: USTC-Hackergame/hackergame2022-writeups
> Original path: players/yezhiyi9670/writeup-yezhiyi9670-render.pdf
> Source: https://github.com/USTC-Hackergame/hackergame2022-writeups/blob/8dd02cd4a1e1208d9e6e2c2c84953ef85845af07/players/yezhiyi9670/writeup-yezhiyi9670-render.pdf
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `hash_cracking`
**Platform:** Unknown
**Difficulty:** 

## Description

47 请输入你的猜测（如 ，输入后回车）： 猜对了！ 猜错了！ 正确答案是： 胜利！ 胜败乃兵家常事，大侠请重新来过吧！

## Concept

47 请输入你的猜测（如 ，输入后回车）： 猜对了！ 猜错了！ 正确答案是： 胜利！ 胜败乃兵家常事，大侠请重新来过吧！

## Objective

Reproduce the documented solution for writeup yezhiyi9670 render and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 使用元素检查器查看页面结构，可以看到表单的结构和提交按钮。
- 2.
- 上。点开路
- 日。如果手动枚举答案，需要超人的毅力。所以不妨直接上脚本。

## Tools

netcat, python, gdb, file, git, dig

## Phases

### analysis: 使用元素检查器查看页面结构，可以看到表单的结构和提交按钮。

的结果是？ 请输入结果 提交

```bash
id
="
captcha1
"
name
="
captcha1
"
placeholder
="
">
```

**Expected:** 338047796900863159884485530374509373931
...
+258128276593527970164589696145985118394

### analysis: 2.

小米 红米

**Expected:** /

### analysis: 上。点开路

活动 软件自由日

**Expected:** https://ftp.lug.ustc.edu.cn

### analysis: 日。如果手动枚举答案，需要超人的毅力。所以不妨直接上脚本。

你全部答错了喵！ 生成一段时间内的所有日期

**Expected:** // ==UserScript==
// @name Hackergame 2022 Questions [cracking]
// @namespace Hackergame 2022
// @require https://cdn.jsdelivr.net/npm/jquery@3.2.1/dist/jquery.min.js
// ==/UserScript==
...
"use strict"
;
...
$
(()
=>
{
// RESET use this: localStorage.setItem('crack-index', '0')
...
let
unpass_str
=
'
'
...
let
genDateList
=
()
=>
{
/*
*/
}
let
trialData
=
genDateList
()
let
$typebox
=
$
(
'input[name=q6]'
)
...
let
isPassed
=
$
(
'.alert'
).
text
().
trim
()
!=
unpass_str
let
currIndex
= +
localStorage.
getItem
(
'crack-index'
)
...
if
(isPassed) {
alert
(
'Something nontrivial!!1'
)
return
}
...
if
(currIndex
>=
trialData.length) {
alert
(
'nmsl'
)
return
}
...
let
nextData
=
trialData[currIndex]
console
.
log
(
"Let's try"
, nextData)
currIndex
+=
1
$typebox.
val
(nextData)
localStorage.
setItem
(
'crack-index'
, currIndex.
toString
())
...
setTimeout
(()
=>
{
$
(
'input[type=submit]'
).
trigger
(
'click'
)
},
50
)
})

### analysis: 方式插入的。

您好， ！ 您在练习中获得的分数为 。

**Expected:** document.
querySelector
(
"#greeting"
).innerHTML
=
"
"
+
username
+
"
"
;
...
document.
querySelector
(
"#score"
).innerHTML
=
"
"
+
score
+
"/100
"
;

### analysis: 。回到伪代码看

编辑 修补程序 将更改应用到输入文

**Expected:** ->
->
jz
jnz

### analysis: 分支已经互换了。接下来选择

件

**Expected:** if
else
->
->

### analysis: 传递的参数。

参数

Documented artifact:
POST
sectok: 4b84be7246339e692b8d8030aa82762d
id: wiki:welcome
rev2[0]: 1662225322
rev2[1]: 1666443973
do: diff
difftype: sidebyside

### analysis: ，选中输入框，修改表单：

输入你的猜测： 44 提交

**Expected:** ...

...

### analysis: 修改成

输入你的猜测： 提交

**Expected:** ...

...

### analysis: 暴力枚举种子。一旦发现匹配的种子，则根据它预测出五个随机数结果。

47 请输入你的猜测（如 ，输入后回车）： 猜对了！ 猜错了！ 正确答案是： 胜利！ 胜败乃兵家常事，大侠请重新来过吧！

```c
int
main
() {
// disable buffering
setvbuf
(
stdin
,
NULL
, _IONBF,
0
);
setvbuf
(
stdout
,
NULL
, _IONBF,
0
);
setvbuf
(
stderr
,
NULL
, _IONBF,
0
);
```

**Expected:** srand
((
unsigned
)
time
(
0
)
+
clock
());
...
printf
(
"Current timestamps is %u\n"
, (
unsigned
)
time
(
0
));
...
unsigned
seed
=
0
;
printf
(
"Give me a timestamp: "
);
scanf
(
"%u"
,
&
seed);
...
printf
(
"Give me two targets: "
);
double
firstAns
=
0.0
;
scanf
(
"%lf"
,
&
firstAns);
double
secondAns
=
0.0
;
scanf
(
"%lf"
,
&
secondAns);
for
(
unsigned
seed1
=
seed
-
150
; seed1
>> Oh, I see, seed could be %u\n"
, seed1);
srand
(seed1);
int
games
=
5
;
int
win
=
0
;
int
lose
=
0
;
char
target[
20
];
char
guess[
2000
];
for
(
int
i
=
games; i
>
0
; i
--
) {
int
M
=
0
;
int
N
=
400000
;
for
(
int
j
=
0
; j
<
N; j
++
) {
double
x
=
rand01
();
double
y
=
rand01
();
if
(x
*
x
+
y
*
y
<
1
) M
++
;
}
double
pi
=
(
double
)M
/
N
*
4
;

### analysis: 按照一般的经验，我们假设系统查询数据库执行的语句是：

风险等级 也许还有别的 数据表 用户名

Documented artifact:
select
?
(
)?
from
?
?
where
?
?
=
'$input'

## Source

- Repository: `USTC-Hackergame/hackergame2022-writeups`
- Path: `players/yezhiyi9670/writeup-yezhiyi9670-render.pdf`
- Commit: `8dd02cd4a1e1208d9e6e2c2c84953ef85845af07`
- URL: https://github.com/USTC-Hackergame/hackergame2022-writeups/blob/8dd02cd4a1e1208d9e6e2c2c84953ef85845af07/players/yezhiyi9670/writeup-yezhiyi9670-render.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
