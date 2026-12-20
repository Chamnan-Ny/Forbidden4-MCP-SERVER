# 4433

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-493BBC137D2D2F67`
> Repository: susers/Writeups
> Original path: 2017/厦门邀请赛/Misc/4433/Writeup.md
> Source: https://github.com/susers/Writeups/blob/2b7977525e55889777895ac24b38ec87ca923d70/2017/厦门邀请赛/Misc/4433/Writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** 2017
**Difficulty:** 

## Description

Step 1 strings 发现末尾奇怪字符串 hexdump观察后 Step 2 据说长得像摩斯码,提取出来转一下得到DELETEME 删除这部分后得到完整的压缩包 Step 3 用PS打开通过修改色阶或曲线等参数后即可发现图片中隐藏的二维码! 扫码得到...--.----...--.. Step 4 这时想到压缩文件的文件名为44333，则有可能是密文分隔的提示，根据提示破解摩斯密码得到VYGUD，但这并不是最终的FLAG，由搜索引擎搜索摩斯密码可知摩斯密码常用的缩写中：VY代表VERY，GUD代表GOOD，则最终FLAG为VERYGOOD

## Concept

Step 1 strings 发现末尾奇怪字符串 hexdump观察后 Step 2 据说长得像摩斯码,提取出来转一下得到DELETEME 删除这部分后得到完整的压缩包 Step 3 用PS打开通过修改色阶或曲线等参数后即可发现图片中隐藏的二维码! 扫码得到...--.----...--.. Step 4 这时想到压缩文件的文件名为44333，则有可能是密文分隔的提示，根据提示破解摩斯密码得到VYGUD，但这并不是最终的FLAG，由搜索引擎搜索摩斯密码可知摩斯密码常用的缩写中：VY代表VERY，GUD代表GOOD，则最终FLAG为VERYGOOD

## Objective

Reproduce the documented solution for 4433 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Steps
- Steps (command 2)

## Tools

strings

## Phases

### analysis: Steps

Step 1 strings 发现末尾奇怪字符串 hexdump观察后 Step 2 据说长得像摩斯码,提取出来转一下得到DELETEME 删除这部分后得到完整的压缩包 Step 3 用PS打开通过修改色阶或曲线等参数后即可发现图片中隐藏的二维码! 扫码得到...--.----...--.. Step 4 这时想到压缩文件的文件名为44333，则有可能是密文分隔的提示，根据提示破解摩斯密码得到VYGUD，但这并不是最终的FLAG，由搜索引擎搜索摩斯密码可知摩斯密码常用的缩写中：VY代表VERY，GUD代表GOOD，则最终FLAG为VERYGOOD

```bash
6516204         {yR
6516341 3#[1
6516377 (sD}
6516424 > > >=>> > = > == >
6516742 pGg>
6517106 ^Fpx
6517374 A.Rw
6517454 mQ}j
```

### analysis: Steps (command 2)

Step 1 strings 发现末尾奇怪字符串 hexdump观察后 Step 2 据说长得像摩斯码,提取出来转一下得到DELETEME 删除这部分后得到完整的压缩包 Step 3 用PS打开通过修改色阶或曲线等参数后即可发现图片中隐藏的二维码! 扫码得到...--.----...--.. Step 4 这时想到压缩文件的文件名为44333，则有可能是密文分隔的提示，根据提示破解摩斯密码得到VYGUD，但这并不是最终的FLAG，由搜索引擎搜索摩斯密码可知摩斯密码常用的缩写中：VY代表VERY，GUD代表GOOD，则最终FLAG为VERYGOOD

```bash
001a9d90  3d 3e 3e 20 3e 20 3e 3d  3e 3e 20 3e 20 3d 20 3e  |=>> > >=>> > = >|
001a9da0  20 3d 3d 20 3e 20 20 20  20 20 20 20 20 20 20 20  | == >           |
001a9db0  20 20 20 20 20 20 20 20  20 20 20 20 20 20 20 20  |                |
```

## Source

- Repository: `susers/Writeups`
- Path: `2017/厦门邀请赛/Misc/4433/Writeup.md`
- Commit: `2b7977525e55889777895ac24b38ec87ca923d70`
- URL: https://github.com/susers/Writeups/blob/2b7977525e55889777895ac24b38ec87ca923d70/2017/厦门邀请赛/Misc/4433/Writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
