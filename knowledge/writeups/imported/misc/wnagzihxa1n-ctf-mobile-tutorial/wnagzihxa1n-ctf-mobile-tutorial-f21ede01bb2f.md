# 2017XCTF&NJCTF-LittleRotatorGame

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-853F3B285B09938D`
> Repository: wnagzihxa1n/CTF-Mobile-Tutorial
> Original path: 2017XCTF-NJCTF/LittleRotatorGame-200/WriteUp.md
> Source: https://github.com/wnagzihxa1n/CTF-Mobile-Tutorial/blob/354e2c28876a5b977e7fa497910c1afbf787d988/2017XCTF-NJCTF/LittleRotatorGame-200/WriteUp.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** 2017 XCTF NJCTF
**Difficulty:** 

## Description

2017XCTF南京站线上赛同时也是NJCTF的Mobile题，一度做的我怀疑人生，题目可以在XCTF OJ上面找到 http://oj.xctf.org.cn/practice/defensetrain/5584ce8300114ceabd14f1fdea1669cd/

## Concept

2017XCTF南京站线上赛同时也是NJCTF的Mobile题，一度做的我怀疑人生，题目可以在XCTF OJ上面找到 http://oj.xctf.org.cn/practice/defensetrain/5584ce8300114ceabd14f1fdea1669cd/

## Objective

Reproduce the documented solution for 2017XCTF&NJCTF-LittleRotatorGame and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 0x01 分析

## Phases

### analysis: 0x01 分析

这是一个纯native的APP，拿到手后看到没有Java层的Activity，当时就把我吓蒙了，上一次看到没有Activity的APP还是Android 4.x的时候，当时允许无Activity跑应用，于是就有好多病毒利用这点搞啊搞...... 题目要继续做啊，临时到谷歌爸爸那里学习 https://developer.android.com/reference/android/app/NativeActivity.html 给的是一个根据手机重力传感器的三个值然后显示相应颜色的APP，看的头都晕了 看不下去了，于是决定先看so，IDA打开so 我去！！！！！！ 这尼玛什么鬼！！！！！！ 200分的题目至于上O-LLVM混淆嘛？？？？？？ 至于如何搞O-LLVM，以后专门整理一篇文章分享一下个人经验 总结出流程 首先通过传感器获取(x, y, z)三个值，之后传入a_process() 当然，a_process()函数也是使用O-LLVM混淆了 调用a_process()后会有一个判断 如果a_process()的返回值不是6，直接和数组对比 如果返回值为6，则调用b_process(

Documented artifact:
>>> hex(0x38A6 + 0x7389F000)
'0x738a28a6'
>>> hex(0x3BE2 + 0x7389F000)
'0x738a2be2'

**Expected:** .rodata:0000785C dword_785C      DCD 2, 7, 5, 3, 2, 9, 4, 1, 3, 6

## Source

- Repository: `wnagzihxa1n/CTF-Mobile-Tutorial`
- Path: `2017XCTF-NJCTF/LittleRotatorGame-200/WriteUp.md`
- Commit: `354e2c28876a5b977e7fa497910c1afbf787d988`
- URL: https://github.com/wnagzihxa1n/CTF-Mobile-Tutorial/blob/354e2c28876a5b977e7fa497910c1afbf787d988/2017XCTF-NJCTF/LittleRotatorGame-200/WriteUp.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
