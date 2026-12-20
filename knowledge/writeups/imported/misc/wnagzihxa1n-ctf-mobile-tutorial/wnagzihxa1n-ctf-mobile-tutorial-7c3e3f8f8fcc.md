# 2017ISCC全国大学生信息安全与对抗技术竞赛Mobile第一题

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AE429D4653C475D7`
> Repository: wnagzihxa1n/CTF-Mobile-Tutorial
> Original path: 2017ISCC/简单到不行-100/WriteUp.md
> Source: https://github.com/wnagzihxa1n/CTF-Mobile-Tutorial/blob/354e2c28876a5b977e7fa497910c1afbf787d988/2017ISCC/简单到不行-100/WriteUp.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** 2017 ISCC
**Difficulty:** 

## Description

题目说了是送分题，应该是送分的，非常传统的套路，Java层获取一个RegCode，然后传入native层进行校验 native层的校验，遍历前一半的数据，每一个加5，然后跟对称的数据进行交换 那么我们还原的代码就是从后面开始遍历，遍历后一半，然后跟对称的数据进行交换 结果 这很明显的是Base64处理过的，拿去还原 需要注意一下，这题使用了动态注册，使用F5的时候，有些怪怪的，直接找关键的代码就行 跟进去，可以看到动态注册的函数调用，双击过去就是待注册函数表

## Concept

题目说了是送分题，应该是送分的，非常传统的套路，Java层获取一个RegCode，然后传入native层进行校验 native层的校验，遍历前一半的数据，每一个加5，然后跟对称的数据进行交换 那么我们还原的代码就是从后面开始遍历，遍历后一半，然后跟对称的数据进行交换 结果 这很明显的是Base64处理过的，拿去还原 需要注意一下，这题使用了动态注册，使用F5的时候，有些怪怪的，直接找关键的代码就行 跟进去，可以看到动态注册的函数调用，双击过去就是待注册函数表

## Objective

Reproduce the documented solution for 2017ISCC全国大学生信息安全与对抗技术竞赛Mobile第一题 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 0x01 分析
- 0x01 分析 (command 2)
- 0x01 分析 (command 3)

## Phases

### analysis: 0x01 分析

题目说了是送分题，应该是送分的，非常传统的套路，Java层获取一个RegCode，然后传入native层进行校验 native层的校验，遍历前一半的数据，每一个加5，然后跟对称的数据进行交换 那么我们还原的代码就是从后面开始遍历，遍历后一半，然后跟对称的数据进行交换 结果 这很明显的是Base64处理过的，拿去还原 需要注意一下，这题使用了动态注册，使用F5的时候，有些怪怪的，直接找关键的代码就行 跟进去，可以看到动态注册的函数调用，双击过去就是待注册函数表

```text
#include 
#include 
#include 
using namespace std;

int main()
{
	char Key[] = "=0HWYl1SE5UQWFfN?I+PEo.UcshU";
	int len = strlen(Key);
	for(int i = len - 1; i >= len / 2; i--)
	{
		Key[i] += 5;
		int temp = Key[len - i - 1];
		Key[len - i - 1] = Key[i];
		Key[i] = temp;
	}
	printf("%s\n", Key);
	return 0;
}
```

### analysis: 0x01 分析 (command 2)

题目说了是送分题，应该是送分的，非常传统的套路，Java层获取一个RegCode，然后传入native层进行校验 native层的校验，遍历前一半的数据，每一个加5，然后跟对称的数据进行交换 那么我们还原的代码就是从后面开始遍历，遍历后一半，然后跟对称的数据进行交换 结果 这很明显的是Base64处理过的，拿去还原 需要注意一下，这题使用了动态注册，使用F5的时候，有些怪怪的，直接找关键的代码就行 跟进去，可以看到动态注册的函数调用，双击过去就是待注册函数表

Documented artifact:
ZmxhZ3tJU0NDSkFWQU5ES1lYWH0=

### analysis: 0x01 分析 (command 3)

题目说了是送分题，应该是送分的，非常传统的套路，Java层获取一个RegCode，然后传入native层进行校验 native层的校验，遍历前一半的数据，每一个加5，然后跟对称的数据进行交换 那么我们还原的代码就是从后面开始遍历，遍历后一半，然后跟对称的数据进行交换 结果 这很明显的是Base64处理过的，拿去还原 需要注意一下，这题使用了动态注册，使用F5的时候，有些怪怪的，直接找关键的代码就行 跟进去，可以看到动态注册的函数调用，双击过去就是待注册函数表

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `wnagzihxa1n/CTF-Mobile-Tutorial`
- Path: `2017ISCC/简单到不行-100/WriteUp.md`
- Commit: `354e2c28876a5b977e7fa497910c1afbf787d988`
- URL: https://github.com/wnagzihxa1n/CTF-Mobile-Tutorial/blob/354e2c28876a5b977e7fa497910c1afbf787d988/2017ISCC/简单到不行-100/WriteUp.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
