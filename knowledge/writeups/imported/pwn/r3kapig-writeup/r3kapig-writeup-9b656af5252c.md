# idek 2022 MISC && OSINT && BlockChain Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B9F51D38F68E0A11`
> Repository: r3kapig/writeup
> Original path: 20230119-idek2022-Misc_OSINT_BlockChain/README.md
> Source: https://github.com/r3kapig/writeup/blob/619a9df412a98292627d4be46010065fe09f50b5/20230119-idek2022-Misc_OSINT_BlockChain/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `format_string`
**Platform:** 20230119 Idek 2022 Misc OSINT BlockChain
**Difficulty:** 

## Description

本比赛的Misc,OSINT,Blockchain题目都比较有趣,且本文会比较注重pyjail和OSINT部分,其中在比赛过程中AK了OSINT,Blockchain和MISC各差一题(都比较接近,有些可惜),当然本writeup中将其全部展示.欢迎大家交互,互相学习进步.喜欢玩国际赛的小伙伴欢迎简历root@r3kapig.com加入我们一起玩,我们会及时和你联系

## Concept

本比赛的Misc,OSINT,Blockchain题目都比较有趣,且本文会比较注重pyjail和OSINT部分,其中在比赛过程中AK了OSINT,Blockchain和MISC各差一题(都比较接近,有些可惜),当然本writeup中将其全部展示.欢迎大家交互,互相学习进步.喜欢玩国际赛的小伙伴欢迎简历root@r3kapig.com加入我们一起玩,我们会及时和你联系

## Objective

Reproduce the documented solution for idek 2022 MISC && OSINT && BlockChain Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- PHPFu...n:
- PHPFu...n: (command 2)
- PHPFu...n: (command 3)
- Manager Of The Year I:

## Tools

socat, python, pwntools, strings, file

## Phases

### analysis: PHPFu...n:

题目限制了只能有以下几个字符 基本思路就是用现有的字符造更多的字符，但是因为只要一报错就会 die() ，所以不能用包括 [].'' 在内的很多方式，只能从现有的开始： 然后通过 strstr 就可以拿到 false = strstr('.',',')，但是还不够，于是就跑去把所有的函数都拿来了（https://www.php.net/manual/zh/indexes.functions.php）： 然后通过 sqrt(strstr('.',',')) 拿到了 0 ，但是拿到数字之后现在并没有什么用，于是想办法放到之前已经有的字符里面看看还能生成什么字符： 多了一个 strspn 那么现在就有任意数字了，接下来就想办法构造 chr 函数： chr 出了就可以开始写 exp 了：

Documented artifact:
In [206]: mapping = {}
     ...: for a, b in combinations('[(,.^)]', 2):
     ...:     x = chr(ord(a) ^ ord(b))
     ...:     if x in mapping:
     ...:         continue
     ...:     mapping[x] = (a, b)
     ...:

In [207]: mapping
Out[207]:
{'s': ('[', '('),
 'w': ('[', ','),
 'u': ('[', '.'),
 '\x05': ('[', '^'),
 'r': ('[', ')'),
 '\x06': ('[', ']'),
 '\x04': ('(', ','),
 'v': ('(', '^'),
 '\x01': ('(', ')'),
 '\x02': (',', '.'),
 'q': (',', ']'),
 'p': ('.', '^'),
 '\x07': ('.', ')'),
 '\x03': ('^', ']'),
 't': (')', ']')}

**Expected:** ([.^])',
...
'c': ('[', '8')
'h': ('[', '3')
'r': ('[', ')')

### analysis: PHPFu...n: (command 2)

题目限制了只能有以下几个字符 基本思路就是用现有的字符造更多的字符，但是因为只要一报错就会 die() ，所以不能用包括 [].'' 在内的很多方式，只能从现有的开始： 然后通过 strstr 就可以拿到 false = strstr('.',',')，但是还不够，于是就跑去把所有的函数都拿来了（https://www.php.net/manual/zh/indexes.functions.php）： 然后通过 sqrt(strstr('.',',')) 拿到了 0 ，但是拿到数字之后现在并没有什么用，于是想办法放到之前已经有的字符里面看看还能生成什么字符： 多了一个 strspn 那么现在就有任意数字了，接下来就想办法构造 chr 函数： chr 出了就可以开始写 exp 了：

Documented artifact:
In [209]: str_funcs = ['addcslashes','addslashes','bin2hex','chop','chr','chunk_​split','convert_​uudecode','convert_​ne
     ...: code','count_​chars','crc32','crypt','echo','explode','fprintf','get_​html_​translation_​table','hebrev','heni
     ...: ','html_​entity_​decode','htmlentities','htmlspecialchars_​decode','htmlspecialchars','implode','join','lcfi't
     ...: ,'levenshtein','localeconv','ltrim','md5_​file','md5','metaphone','money_​format','nl_​langinfo','nl2br','nure
     ...: _​format','ord','parse_​str','print','printf','quoted_​printable_​decode','quoted_​printable_​encode','quote',
     ...: rtrim','setlocale','sha1_​file','sha1','similar_​text','soundex','sprintf','sscanf','str_​contains','str_​eniw
     ...: th','str_​getcsv','str_​ireplace','str_​pad','str_​repeat','str_​replace','str_​rot13','str_​shuffle','str_​s'
     ...: tr_​starts_​with','str_​word_​count','strcasecmp','strchr','strcmp','strcoll','strcspn','strip_​tags','striphs
     ...: es','stripos','stripslashes','stristr','strlen','strnatcasecmp','strnatcmp','strncasecmp','strncmp','strpbrk'
     ...: ,'strpos','strrchr','strrev','strri

**Expected:** ([.^])',
...
'c': ('[', '8')
'h': ('[', '3')
'r': ('[', ')')

### analysis: PHPFu...n: (command 3)

题目限制了只能有以下几个字符 基本思路就是用现有的字符造更多的字符，但是因为只要一报错就会 die() ，所以不能用包括 [].'' 在内的很多方式，只能从现有的开始： 然后通过 strstr 就可以拿到 false = strstr('.',',')，但是还不够，于是就跑去把所有的函数都拿来了（https://www.php.net/manual/zh/indexes.functions.php）： 然后通过 sqrt(strstr('.',',')) 拿到了 0 ，但是拿到数字之后现在并没有什么用，于是想办法放到之前已经有的字符里面看看还能生成什么字符： 多了一个 strspn 那么现在就有任意数字了，接下来就想办法构造 chr 函数： chr 出了就可以开始写 exp 了：

Documented artifact:
In [211]: phpfuncs = []
     ...: with open("/phpfuncs.txt",'r', encoding='utf8') as f:
     ...:     phpfuncs = f.read().split(',')
     ...:

In [212]: for func in phpfuncs:
     ...:     if all(c in mapping for c in func):
     ...:         print(func)
     ...:
sqrt
strstr
strtr

**Expected:** ([.^])',
...
'c': ('[', '8')
'h': ('[', '3')
'r': ('[', ')')

### analysis: Manager Of The Year I:

此题和AI毫无关系，训练数据和x全都是多余的 如果第一个数是y，可以第一次全猜0，第二次第一个数是1，其他是0，这样就从MSE可以得到y^2-(y-1)^2=2y-1，从而可以知道y。猜366次就能知道每个数

```python
from pwn import *
import re
conn=remote("manager-of-the-year-1.chal.idek.team",1337)
conn.sendline()
conn.recvuntil(") for 2023:")
conn.sendline(" ".join(["0"]*365))
u=conn.recvuntil(") for 2023:")
u=(float(re.findall(b"\((.*?)\)",u)[0])**2)*365
z=[]
for i in range(365):
    print(i)
    conn.sendline(" ".join(["1" if j==i else "0" for j in range(365)]))
    v=conn.recvuntil(") for 2023:")
    v=(float(re.findall(b"\((.*?)\)",v)[0])**2)*365
    z.append((u-v+1)/2)
conn.sendline(" ".join([str(i) for i in z]))
conn.interactive()
```

### analysis: Manager Of The Year 2:

此题和AI也毫无关系，本质上是一个高维优化题目，对365个变量的每个进行一次golden-section search，就能把MSE降低到要求

```python
from pwn import *
import re
conn=remote("manager-of-the-year-2.chal.idek.team",1337)
conn.sendline()
print(conn.recvuntil(") for 2023:"))
def guess(v):
    conn.sendline(" ".join([str(i) for i in v]))
    u=conn.recvuntil(") for 2023:", timeout=1)
    return b'neural' in u

import math
gr=(math.sqrt(5)-1)/2
v=[100*gr*gr]*365
guess(v)
for i in range(365):
    l=0
    ll=100*gr*gr
    rr=100*gr
    r=100
    guesscnt=0
    while (guesscnt0.1187):
        oldv=v[:]
        v[i]=rr
        guesscnt=guesscnt+1
        if guess(v):
            guesscnt=guesscnt+1
            v=oldv[:]
            t=guess(v)
            r=rr
            rr=ll
            ll=gr*l+gr*gr*r
            l,ll,rr,r=r,rr,ll,l
        else:
            l=ll
            ll=rr
            rr=gr*r+gr*gr*l
    print(i)

conn.sendline(" ".join([str(i) for i in v]))
conn.interactive()
```

### analysis: Malbolge I: Gluttony

构造一个类似 echo 的 opcode 转换为Malbolge标准形式 然后就可以任意输入要执行的代码了，比如

Documented artifact:
op*/</</</</</</</</</</</</</</</</</</</</</</</</</</</</<

### analysis: Malbolge I: Gluttony (command 2)

构造一个类似 echo 的 opcode 转换为Malbolge标准形式 然后就可以任意输入要执行的代码了，比如

Documented artifact:
D=%r_p]n[lYjWhUfSdQbO`M^K\IZGXEVCTAR?P=N;L9J7H5F3D1B/@->+<):'

### analysis: Malbolge I: Gluttony (command 3)

构造一个类似 echo 的 opcode 转换为Malbolge标准形式 然后就可以任意输入要执行的代码了，比如

```python
__import__("os").system("sh")
```

### analysis: Malbolge II: Greed

这次不能用stdin了，同时还把crazy操作的函数改为每次随机的映射表。用这里的生成器https://github.com/wallstop/MalbolgeGenerator，同样修改crazyOperation函数，再尝试生成即可。注意到有一些crazy表比较容易生成，所以需要多尝试交互几次。 比较短的代码应该更容易生成，因此使用 当时成功的数据如下

Documented artifact:
crazy = [[2, 1, 1], [0, 1, 0], [2, 0, 2]] 
DCB$@?!=65498x054-,1q).-m%*j"!~}$#"!~`|{tsxqYonmrqSRhmledcKaf_d]b[ZYAWV>Tb%A:">~7&BA@9!7=SX:VU7S
RKPIH0FKJC+*F?>=<A@"8=<;{X8VC

**Expected:** eval(input())

### analysis: Malbolge III: Wrath

同样用生成器https://github.com/wallstop/MalbolgeGenerator，修改 findString 函数的 count 阈值，可以搜到更短的Malbolge代码，我改到了 10 依然用 搜到了这个

```python
eval(input())
```

### analysis: Malbolge III: Wrath (command 2)

同样用生成器https://github.com/wallstop/MalbolgeGenerator，修改 findString 函数的 count 阈值，可以搜到更短的Malbolge代码，我改到了 10 依然用 搜到了这个

Documented artifact:
'C<;:?87[;:3216543,P*/.-,+*#"!E%${zy~w=^ts[wpunVrTji/PledLbJIHG]\aZBAW?UT<X:VUTSLKJ2HMLK-CgA
@?D&%;:9!=6;43W70/S-,+0)M-&+$H"!&%|#z!~wv{tyxqYoWmlkpihmle+iba'e%p

### analysis: Malbolge3 Revenge:

这次不能用eval了，考虑直接使用os.system 由于题目用了exec，可以执行多条代码，所以可以用这个更短的 通过搜索发现了一个比较高效的生成器http://zb3.me/malbolge-tools/#generator，用它的第二个模式生成，Max branches between progress设成7就可以找到满足长度要求的结果

Documented artifact:
(&B;_#87[}43Wy0/Su,+Oq('KmkHih~Df{z@>a_N;:xqY6WWVk1/{g,kd*Lt`H%cF!D_B|z>yf+dctr7_p]O2lkE.hfG)db=<w;99sq

**Expected:** __import__('os').system('sh')
...
import os;os.system("sh")

## Source

- Repository: `r3kapig/writeup`
- Path: `20230119-idek2022-Misc_OSINT_BlockChain/README.md`
- Commit: `619a9df412a98292627d4be46010065fe09f50b5`
- URL: https://github.com/r3kapig/writeup/blob/619a9df412a98292627d4be46010065fe09f50b5/20230119-idek2022-Misc_OSINT_BlockChain/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
