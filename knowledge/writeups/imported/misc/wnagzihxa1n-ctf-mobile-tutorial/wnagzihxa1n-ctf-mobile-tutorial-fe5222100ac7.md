# 2017XCTF&NJCTF-easycrack

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B2CD0337A282E2AD`
> Repository: wnagzihxa1n/CTF-Mobile-Tutorial
> Original path: 2017XCTF-NJCTF/easycrack-100/WriteUp.md
> Source: https://github.com/wnagzihxa1n/CTF-Mobile-Tutorial/blob/354e2c28876a5b977e7fa497910c1afbf787d988/2017XCTF-NJCTF/easycrack-100/WriteUp.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** 2017 XCTF NJCTF
**Difficulty:** 

## Description

2017XCTF南京站线上赛的题目，同时也是2017NJCTF的题目，可以在XCTF OJ上面找到，分值100 http://oj.xctf.org.cn/practice/defensetrain/6e65e388244c434ca9b6d7c3f1e5aa81/

## Concept

2017XCTF南京站线上赛的题目，同时也是2017NJCTF的题目，可以在XCTF OJ上面找到，分值100 http://oj.xctf.org.cn/practice/defensetrain/6e65e388244c434ca9b6d7c3f1e5aa81/

## Objective

Reproduce the documented solution for 2017XCTF&NJCTF-easycrack and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 0x01 分析
- 0x01 分析 (command 2)
- 0x01 分析 (command 3)

## Phases

### analysis: 0x01 分析

在Java层没有太多逻辑，对输入框进行监听，当有输入的时候调用native层的函数进行校验 IDA载入so，没有动态注册，直接分析parseText()函数 前面会调用Java层的meaasgeMe()函数 而messageMe"()函数的功能是获取包名的最后一个串 写个代码跑 结果输出 然后这个传入native层，转为char数组 接着利用这个字符串对输入的字符串进行循环异或，就是把这个串循环复制自己，一个接一个，然后跟输入串长度一样，进行异或 异或后存在新malloc出来的空间，首地址指针pvInput_new 然后是一个key，这里有的同学如果没有经验的话可能会看不出来这是RC4加密的key 我看出这里是RC4加密的思路可以分享一下： 首先是这个key，如果你那里是三个很奇怪的数字，可以右键然后看R，就会和我这里一样的显示了 加下来有两个j_j_j开头的函数，如果没有看出这里是RC4加密的秘钥初始化的话可以跟进去 跟到最里面的实现，RC4的秘钥初始化有比较明显的特征 然后是后面的加密过程 跟进去，到最里面的实现过程，很明显的RC4加密 最后的逻辑非常清楚，就是拷贝RC4加密后的数

Documented artifact:
public String messageMe() {
    String result = "";
    int t = 51;
    String[] paname = getApplicationContext().getPackageName().split("\\.");
    for (char ch : paname[paname.length - 1].toCharArray()) {
        t ^= ch;
        result = result + ((char) t);
    }
    return result;
}

**Expected:** It_s_a_easyCrack_for_beginners

### analysis: 0x01 分析 (command 2)

在Java层没有太多逻辑，对输入框进行监听，当有输入的时候调用native层的函数进行校验 IDA载入so，没有动态注册，直接分析parseText()函数 前面会调用Java层的meaasgeMe()函数 而messageMe"()函数的功能是获取包名的最后一个串 写个代码跑 结果输出 然后这个传入native层，转为char数组 接着利用这个字符串对输入的字符串进行循环异或，就是把这个串循环复制自己，一个接一个，然后跟输入串长度一样，进行异或 异或后存在新malloc出来的空间，首地址指针pvInput_new 然后是一个key，这里有的同学如果没有经验的话可能会看不出来这是RC4加密的key 我看出这里是RC4加密的思路可以分享一下： 首先是这个key，如果你那里是三个很奇怪的数字，可以右键然后看R，就会和我这里一样的显示了 加下来有两个j_j_j开头的函数，如果没有看出这里是RC4加密的秘钥初始化的话可以跟进去 跟到最里面的实现，RC4的秘钥初始化有比较明显的特征 然后是后面的加密过程 跟进去，到最里面的实现过程，很明显的RC4加密 最后的逻辑非常清楚，就是拷贝RC4加密后的数

Documented artifact:
public class Main {
	
	public static void main(String[] args) throws Exception{
		String result = "";
        int t = 51;
        String[] paname = "com.njctf.mobile.easycrack".split("\\.");
        for (char ch : paname[paname.length - 1].toCharArray()) {
        	//System.out.println(ch);
            t ^= ch;
            result = result + ((char) t);
        }
        System.out.println(result);
	}
}

**Expected:** It_s_a_easyCrack_for_beginners

### analysis: 0x01 分析 (command 3)

在Java层没有太多逻辑，对输入框进行监听，当有输入的时候调用native层的函数进行校验 IDA载入so，没有动态注册，直接分析parseText()函数 前面会调用Java层的meaasgeMe()函数 而messageMe"()函数的功能是获取包名的最后一个串 写个代码跑 结果输出 然后这个传入native层，转为char数组 接着利用这个字符串对输入的字符串进行循环异或，就是把这个串循环复制自己，一个接一个，然后跟输入串长度一样，进行异或 异或后存在新malloc出来的空间，首地址指针pvInput_new 然后是一个key，这里有的同学如果没有经验的话可能会看不出来这是RC4加密的key 我看出这里是RC4加密的思路可以分享一下： 首先是这个key，如果你那里是三个很奇怪的数字，可以右键然后看R，就会和我这里一样的显示了 加下来有两个j_j_j开头的函数，如果没有看出这里是RC4加密的秘钥初始化的话可以跟进去 跟到最里面的实现，RC4的秘钥初始化有比较明显的特征 然后是后面的加密过程 跟进去，到最里面的实现过程，很明显的RC4加密 最后的逻辑非常清楚，就是拷贝RC4加密后的数

Documented artifact:
V7D=^,M.E

**Expected:** It_s_a_easyCrack_for_beginners

## Source

- Repository: `wnagzihxa1n/CTF-Mobile-Tutorial`
- Path: `2017XCTF-NJCTF/easycrack-100/WriteUp.md`
- Commit: `354e2c28876a5b977e7fa497910c1afbf787d988`
- URL: https://github.com/wnagzihxa1n/CTF-Mobile-Tutorial/blob/354e2c28876a5b977e7fa497910c1afbf787d988/2017XCTF-NJCTF/easycrack-100/WriteUp.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
