# 2017XCTF&NJCTF-SafeBox

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-649524C8452B265B`
> Repository: wnagzihxa1n/CTF-Mobile-Tutorial
> Original path: 2017XCTF-NJCTF/SafeBox-100/WriteUp.md
> Source: https://github.com/wnagzihxa1n/CTF-Mobile-Tutorial/blob/354e2c28876a5b977e7fa497910c1afbf787d988/2017XCTF-NJCTF/SafeBox-100/WriteUp.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2017 XCTF NJCTF
**Difficulty:** 

## Description

2017XCTF&NJCTF线上赛的Mobile题，纯Java层，分值100，可以在XCTF OJ上找到 http://oj.xctf.org.cn/practice/defensetrain/f9579c8bc29141228376918b10ba4b89/

## Concept

2017XCTF&NJCTF线上赛的Mobile题，纯Java层，分值100，可以在XCTF OJ上找到 http://oj.xctf.org.cn/practice/defensetrain/f9579c8bc29141228376918b10ba4b89/

## Objective

Reproduce the documented solution for 2017XCTF&NJCTF-SafeBox and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 0x01 分析
- 0x01 分析 (command 2)
- 0x01 分析 (command 3)

## Phases

### analysis: 0x01 分析

大概的意思就是说，输入一个数字，然后结果一系列的判断，输出Flag 鉴于数字的判断范围已经知道，写个代码遍历一下就行了，然而比较懒，直接用反编译出来的Java代码 输出 然而Problem Description是这样描述的 那这个#肯定是不对的，继续思考，发现还有一个类androidTest 和之前的Activity内容类似，尝试遍历这个类的代码 输出 那么Flag就有了

Documented artifact:
package test;

public class Main {
	
	public static void main(String[] args) throws Exception{
		
        for(int v4 = 10000001; v4  10000000 && v4 < 99999999) {
                int v7 = 1;
                int v8 = 10000000;
                int v3 = 1;
                if(Math.abs(v4 / 1000 % 100 - 36) == 3 && v4 % 1000 % 584 == 0) {
                    int v5 = 0;
                    while(v5 < 4) {
                        if(v4 / v7 % 10 != v4 / v8 % 10) {
                            v3 = 0;
                        }
                        else {
                            v7 *= 10;
                            v8 /= 10;
                            ++v5;
                            continue;
                        }

                        break;
                    }

                    if(v3 != 1) {
                        continue;
                    }

                    System.out.println(v6 + (((char)(v4 / 1000000))) + (((char)(v4 / 10000 % 100))) + (((char)(v4 / 100 % 100))) + "f4n}");
                }
            }
        }
	}
}

### analysis: 0x01 分析 (command 2)

大概的意思就是说，输入一个数字，然后结果一系列的判断，输出Flag 鉴于数字的判断范围已经知道，写个代码遍历一下就行了，然而比较懒，直接用反编译出来的Java代码 输出 然而Problem Description是这样描述的 那这个#肯定是不对的，继续思考，发现还有一个类androidTest 和之前的Activity内容类似，尝试遍历这个类的代码 输出 那么Flag就有了

Documented artifact:
<REDACTED_FLAG>

### analysis: 0x01 分析 (command 3)

大概的意思就是说，输入一个数字，然后结果一系列的判断，输出Flag 鉴于数字的判断范围已经知道，写个代码遍历一下就行了，然而比较懒，直接用反编译出来的Java代码 输出 然而Problem Description是这样描述的 那这个#肯定是不对的，继续思考，发现还有一个类androidTest 和之前的Activity内容类似，尝试遍历这个类的代码 输出 那么Flag就有了

Documented artifact:
Don't believe what you saw.

The flag's format is <REDACTED_FLAG>

## Source

- Repository: `wnagzihxa1n/CTF-Mobile-Tutorial`
- Path: `2017XCTF-NJCTF/SafeBox-100/WriteUp.md`
- Commit: `354e2c28876a5b977e7fa497910c1afbf787d988`
- URL: https://github.com/wnagzihxa1n/CTF-Mobile-Tutorial/blob/354e2c28876a5b977e7fa497910c1afbf787d988/2017XCTF-NJCTF/SafeBox-100/WriteUp.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
