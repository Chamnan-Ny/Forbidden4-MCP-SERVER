# 2015XCTF&RCTF-where

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2B08E5A6C1DFD5F2`
> Repository: wnagzihxa1n/CTF-Mobile-Tutorial
> Original path: 2015XCTF-RCTF/where-200/WriteUp.md
> Source: https://github.com/wnagzihxa1n/CTF-Mobile-Tutorial/blob/354e2c28876a5b977e7fa497910c1afbf787d988/2015XCTF-RCTF/where-200/WriteUp.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** 2015 XCTF RCTF
**Difficulty:** 

## Description

使用JEB反编译，发现逻辑很是简单 输入用户名和密码，长度要相等，用户名和密码的逆序串相等则输出字符串 返回Flag Oops，出题的大佬良心发现故意来个简单的？？？？？？ Too simple sometimes naive 看文件夹结构，精简了一些布局文件 有两处看起来值得注意，一个是assets文件夹，另一个是签名文件夹下的y 熟悉Dex文件结构的同学应该很清楚这是abc文件其实就是Dex的Dex Header，长度是0x70 再看y，一眼看不出是什么，我一开始猜想y会不会是Dex后面的数据，出题人把它拆分了，但是怎么都合并不上 到这里，思路真的就断了，当我看着y发呆的时候，突然注意到CERT.RSA文件的大小不正常 按照常理，这个应该只有1kb左右 这个为什么这么大？？？？？？ 由于一直对前面的Dex Header念念不忘，抱着打死出题人也要找出Dex后面数据的决心，我做了一个大胆的猜测，Dex后面的数据肯定在这里！！！！！！ 找到1kb左右偏移的地方，左边偏移是十进制形式 看到了关键的字眼KEY=Misc@inf0#fjhx11，这可能是在告诉我们秘钥 接下来看到DEX=，这个意味着后面的数据就是Dex Header以后的数据，再结合前面的KEY，说明这一片数据应该是被加密了，Dex Header后面是String Ids，是一片很整齐的数据，而这里乱七八糟的，明显是加密了 我们把它拷贝出来，就在看最后的数据长度的时候，发现另一个关键信息aes-128-cbc 这是在告诉我们加密方式 搞过openssl的同学肯定记得这个，虽然到现在我也不知道到底help是哪个命令 所

## Concept

使用JEB反编译，发现逻辑很是简单 输入用户名和密码，长度要相等，用户名和密码的逆序串相等则输出字符串 返回Flag Oops，出题的大佬良心发现故意来个简单的？？？？？？ Too simple sometimes naive 看文件夹结构，精简了一些布局文件 有两处看起来值得注意，一个是assets文件夹，另一个是签名文件夹下的y 熟悉Dex文件结构的同学应该很清楚这是abc文件其实就是Dex的Dex Header，长度是0x70 再看y，一眼看不出是什么，我一开始猜想y会不会是Dex后面的数据，出题人把它拆分了，但是怎么都合并不上 到这里，思路真的就断了，当我看着y发呆的时候，突然注意到CERT.RSA文件的大小不正常 按照常理，这个应该只有1kb左右 这个为什么这么大？？？？？？ 由于一直对前面的Dex Header念念不忘，抱着打死出题人也要找出Dex后面数据的决心，我做了一个大胆的猜测，Dex后面的数据肯定在这里！！！！！！ 找到1kb左右偏移的地方，左边偏移是十进制形式 看到了关键的字眼KEY=Misc@inf0#fjhx11，这可能是在告诉我们秘钥 接下来看到DEX=，这个意味着后面的数据就是Dex Header以后的数据，再结合前面的KEY，说明这一片数据应该是被加密了，Dex Header后面是String Ids，是一片很整齐的数据，而这里乱七八糟的，明显是加密了 我们把它拷贝出来，就在看最后的数据长度的时候，发现另一个关键信息aes-128-cbc 这是在告诉我们加密方式 搞过openssl的同学肯定记得这个，虽然到现在我也不知道到底help是哪个命令 所

## Objective

Reproduce the documented solution for 2015XCTF&RCTF-where and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 0x01 分析
- 0x01 分析 (command 2)
- 0x01 分析 (command 3)

## Tools

file, openssl

## Phases

### analysis: 0x01 分析

使用JEB反编译，发现逻辑很是简单 输入用户名和密码，长度要相等，用户名和密码的逆序串相等则输出字符串 返回Flag Oops，出题的大佬良心发现故意来个简单的？？？？？？ Too simple sometimes naive 看文件夹结构，精简了一些布局文件 有两处看起来值得注意，一个是assets文件夹，另一个是签名文件夹下的y 熟悉Dex文件结构的同学应该很清楚这是abc文件其实就是Dex的Dex Header，长度是0x70 再看y，一眼看不出是什么，我一开始猜想y会不会是Dex后面的数据，出题人把它拆分了，但是怎么都合并不上 到这里，思路真的就断了，当我看着y发呆的时候，突然注意到CERT.RSA文件的大小不正常 按照常理，这个应该只有1kb左右 这个为什么这么大？？？？？？ 由于一直对前面的Dex Header念念不忘，抱着打死出题人也要找出Dex后面数据的决心，我做了一个大胆的猜测，Dex后面的数据肯定在这里！！！！！！ 找到1kb左右偏移的地方，左边偏移是十进制形式 看到了关键的字眼KEY=Misc@inf0#fjhx11，这可能是在告诉我们秘钥 接下来看到DEX=，这

Documented artifact:
│  AndroidManifest.xml
│  classes.dex
│  resources.arsc
│  
├─assets
│      abc
│      flag
│      
├─META-INF
│      CERT.RSA
│      CERT.SF
│      MANIFEST.MF
│      y
│      
└─res
......
    │      
    └─menu
            main.xml

**Expected:** [root@wnagzihxa1n /home/wnagzihxa1n]# openssl -h
openssl:Error: '-h' is an invalid command.

Standard commands
asn1parse         ca                ciphers           cms               
crl               crl2pkcs7         dgst              dh                
dhparam           dsa               dsaparam          ec                
ecparam           enc               engine            errstr            
gendh             gendsa            genpkey           genrsa            
nseq              ocsp              passwd            pkcs12            
pkcs7             pkcs8             pkey              pkeyparam         
pkeyutl           prime             rand              req               
rsa               rsautl            s_client          s_server          
s_time            sess_id           smime             speed             
spkac             srp               ts                verify            
version           x509              

Message Digest commands (see the `dgst' command 
...
[root@wnagzihxa1n /home/wnagzihxa1n]# openssl aes-128-cbc -d -k "Misc@inf0#fjhx11" -nosalt -in encDexBody -out decDexBody
...
h3ll02_GetfLag

### analysis: 0x01 分析 (command 2)

使用JEB反编译，发现逻辑很是简单 输入用户名和密码，长度要相等，用户名和密码的逆序串相等则输出字符串 返回Flag Oops，出题的大佬良心发现故意来个简单的？？？？？？ Too simple sometimes naive 看文件夹结构，精简了一些布局文件 有两处看起来值得注意，一个是assets文件夹，另一个是签名文件夹下的y 熟悉Dex文件结构的同学应该很清楚这是abc文件其实就是Dex的Dex Header，长度是0x70 再看y，一眼看不出是什么，我一开始猜想y会不会是Dex后面的数据，出题人把它拆分了，但是怎么都合并不上 到这里，思路真的就断了，当我看着y发呆的时候，突然注意到CERT.RSA文件的大小不正常 按照常理，这个应该只有1kb左右 这个为什么这么大？？？？？？ 由于一直对前面的Dex Header念念不忘，抱着打死出题人也要找出Dex后面数据的决心，我做了一个大胆的猜测，Dex后面的数据肯定在这里！！！！！！ 找到1kb左右偏移的地方，左边偏移是十进制形式 看到了关键的字眼KEY=Misc@inf0#fjhx11，这可能是在告诉我们秘钥 接下来看到DEX=，这

```text
Magic Number   : 6465780A30333500
checksum       : F2F21D17--->0x171DF2F2
signature      : EF460EE1CAD15E850483A631BE08972BB135F3A2
file size      : 30D11300--->0x0013D130
header size    : 70000000--->0x00000070
endian tag     : 78563412--->0x12345678
link size      : 00000000--->0x00000000
link off       : 00000000--->0x00000000
map off        : 60F40200--->0x0002F460
string_ids size: 69240000--->0x00002469
string_ids off : 70000000--->0x00000070
type_ids size  : 8A040000--->0x0000048A
type_ids off   : 14920000--->0x00009214
proto_ids size : 4C060000--->0x0000064C
proto_ids off  : 3CA40000--->0x0000A43C
field_ids size : D80D0000--->0x00000DD8
field_ids off  : CCEF0000--->0x0000EFCC
method_ids size: 14220000--->0x00002214
method_ids off : 8C5E0100--->0x00015E8C
class_defs size: E4020000--->0x000002E4
class_defs off : 2C6F0200--->0x00026F2C
data size      : D0DC1000--->0x0010DCD0
data off       : 60F40200--->0x0002F460
```

**Expected:** [root@wnagzihxa1n /home/wnagzihxa1n]# openssl -h
openssl:Error: '-h' is an invalid command.

Standard commands
asn1parse         ca                ciphers           cms               
crl               crl2pkcs7         dgst              dh                
dhparam           dsa               dsaparam          ec                
ecparam           enc               engine            errstr            
gendh             gendsa            genpkey           genrsa            
nseq              ocsp              passwd            pkcs12            
pkcs7             pkcs8             pkey              pkeyparam         
pkeyutl           prime             rand              req               
rsa               rsautl            s_client          s_server          
s_time            sess_id           smime             speed             
spkac             srp               ts                verify            
version           x509              

Message Digest commands (see the `dgst' command 
...
[root@wnagzihxa1n /home/wnagzihxa1n]# openssl aes-128-cbc -d -k "Misc@inf0#fjhx11" -nosalt -in encDexBody -out decDexBody
...
h3ll02_GetfLag

### analysis: 0x01 分析 (command 3)

使用JEB反编译，发现逻辑很是简单 输入用户名和密码，长度要相等，用户名和密码的逆序串相等则输出字符串 返回Flag Oops，出题的大佬良心发现故意来个简单的？？？？？？ Too simple sometimes naive 看文件夹结构，精简了一些布局文件 有两处看起来值得注意，一个是assets文件夹，另一个是签名文件夹下的y 熟悉Dex文件结构的同学应该很清楚这是abc文件其实就是Dex的Dex Header，长度是0x70 再看y，一眼看不出是什么，我一开始猜想y会不会是Dex后面的数据，出题人把它拆分了，但是怎么都合并不上 到这里，思路真的就断了，当我看着y发呆的时候，突然注意到CERT.RSA文件的大小不正常 按照常理，这个应该只有1kb左右 这个为什么这么大？？？？？？ 由于一直对前面的Dex Header念念不忘，抱着打死出题人也要找出Dex后面数据的决心，我做了一个大胆的猜测，Dex后面的数据肯定在这里！！！！！！ 找到1kb左右偏移的地方，左边偏移是十进制形式 看到了关键的字眼KEY=Misc@inf0#fjhx11，这可能是在告诉我们秘钥 接下来看到DEX=，这

Documented artifact:
string_ids size: 69240000--->0x00002469
string_ids off : 70000000--->0x00000070

**Expected:** [root@wnagzihxa1n /home/wnagzihxa1n]# openssl -h
openssl:Error: '-h' is an invalid command.

Standard commands
asn1parse         ca                ciphers           cms               
crl               crl2pkcs7         dgst              dh                
dhparam           dsa               dsaparam          ec                
ecparam           enc               engine            errstr            
gendh             gendsa            genpkey           genrsa            
nseq              ocsp              passwd            pkcs12            
pkcs7             pkcs8             pkey              pkeyparam         
pkeyutl           prime             rand              req               
rsa               rsautl            s_client          s_server          
s_time            sess_id           smime             speed             
spkac             srp               ts                verify            
version           x509              

Message Digest commands (see the `dgst' command 
...
[root@wnagzihxa1n /home/wnagzihxa1n]# openssl aes-128-cbc -d -k "Misc@inf0#fjhx11" -nosalt -in encDexBody -out decDexBody
...
h3ll02_GetfLag

## Source

- Repository: `wnagzihxa1n/CTF-Mobile-Tutorial`
- Path: `2015XCTF-RCTF/where-200/WriteUp.md`
- Commit: `354e2c28876a5b977e7fa497910c1afbf787d988`
- URL: https://github.com/wnagzihxa1n/CTF-Mobile-Tutorial/blob/354e2c28876a5b977e7fa497910c1afbf787d988/2015XCTF-RCTF/where-200/WriteUp.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
