# Hackergame 题解 by Das Schloss

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5C5E365E77668AC6`
> Repository: USTC-Hackergame/hackergame2023-writeups
> Original path: players/das_schloss/hg.md
> Source: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/das_schloss/hg.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: osint

**Category:** `osint`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

今年是来玩 Hackergame 的第三年了，这三年一直保持着打死不交 flag 的~~优良传统~~，前两年基本做不出啥题，今年前几天都没空打，属于半程入场的，本来想能进前十就把 flag 都交了，结果一算只有 6200 分，才第 12 （不过如果能把我卡住的希尔第三问做出来就能第 10 了），所以就算了，不过今年 writeup 还是打算写一个的，写 writeup 的过程也是重新复习解题思路和知识的过程（ 打 hackergame 还是能学到很多东西的，明年有机会再来吧（

## Concept

今年是来玩 Hackergame 的第三年了，这三年一直保持着打死不交 flag 的~~优良传统~~，前两年基本做不出啥题，今年前几天都没空打，属于半程入场的，本来想能进前十就把 flag 都交了，结果一算只有 6200 分，才第 12 （不过如果能把我卡住的希尔第三问做出来就能第 10 了），所以就算了，不过今年 writeup 还是打算写一个的，写 writeup 的过程也是重新复习解题思路和知识的过程（ 打 hackergame 还是能学到很多东西的，明年有机会再来吧（

## Objective

Reproduce the documented solution for Hackergame 题解 by Das Schloss and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 组委会模拟器
- HTTP 集邮册
- 🪐 流式星球
- 🪐 低带宽星球

## Tools

burpsuite, curl, netcat, python, pwntools, gdb, file, git, docker, pycryptodome, sage

## Phases

### analysis: 组委会模拟器

还是先 Burp Suite 抓包，发现首先会进行一个 getMessages 的请求，服务器会传回所有消息以及 timestamp ，然后删除消息会发包 deleteMessage ，拿 flag 请求 getflag ，那么只要先用正则找出需要撤回的消息，然后到点发包撤回它，最后 getflag 就行了

```python
import requests
import json
import re
import time
import tqdm

headers = {
'Content-Length': '0',
'Accept': 'application/json, text/plain, */*',
'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/118.0.5993.90 Safari/537.36',
'Accept-Encoding': 'gzip, deflate, br',
'Accept-Language': 'zh-CN,zh;q=0.9',
'Cookie': 'session=xxxxx',
'Connection': 'close'} # cookie里的session自己换

r = requests.post('http://{target_ip}:10021/api/getMessages', headers = headers)

res = r.text

m = json.loads(res)

fom = "%Y-%m-%dT%H:%M:%S.%f%z"

timestamp = time.mktime(time.strptime(m['server_starttime'], fom)) + 28800

mes = m['messages']

delete = []

for i in range(1000):
    temp = mes[i]['text']
    # print(temp)
    if(re.search('hack\[[a-z]+\]',temp)):
        delete.append(i)

print(len(delete))

for i in tqdm.tqdm(delete):
    tm = timestamp + float(mes[i]['delay'])
    while True:
        if tm < time.time() < tm + 3:
            rd = requests.post('http://{target_ip}:10021/api/deleteMessage', headers = headers, json = {"id": i})
            #print(rd.text)#print(json.loads(rd.text))#["error"])
            break

rf = requests.post('http://{target_ip}:10021/api/getflag', headers = headers)

print(rf.text)
```

### analysis: HTTP 集邮册

按着 MDN 上面关于状态码的描述来试，下面是我的构造 501 比赛时搞不出来，但现在懂了（大概

Documented artifact:
# NO
GET / \r\n
Host: example.com\r\n\r\n

# 100
GET / HTTP/1.1\r\n
Host: example.com\r\n
Expect: 100-continue\r\n\r\n

# 200
GET / HTTP/1.1\r\n
Host: example.com\r\n\r\n

# 206
GET / HTTP/1.1\r\n
Host: example.com\r\n
Range: bytes=0-9\r\n\r\n

# 304
GET / HTTP/1.1\r\n
Host: example.com\r\n
If-Modified-Since: Tue, 15 Aug 2023 17:03:04 GMT\r\n\r\n

# 400
GET HTTP/1.1\r\n
Host: example.com\r\n\r\n

# 404
GET /111 HTTP/1.1\r\n
Host: example.com\r\n\r\n

# 405
POST / HTTP/1.1\r\n
Host: example.com\r\n\r\n

# 412
GET / HTTP/1.1\r\n
Host: example.com\r\n
If-Unmodified-Since: Tue, 15 Aug 2023 17:03:02 GMT\r\n\r\n

# 413
GET / HTTP/1.1\r\n
Host: example.com\r\n
Content-Length: 1000000000\r\n\r\n

# 414
POST /A*1000 HTTP/1.1\r\n
Host: example.com\r\n\r\n

# 416
GET / HTTP/1.1\r\n
Host: example.com\r\n
Range: bytes=50000-50999\r\n\r\n

# 505
GET / HTTP/2\r\n
Host: example.com\r\n\r\n

### analysis: 🪐 流式星球

简单来说题目就是把一个视频给一维化了，还贴心地去掉了最后的不知道多少比特的信息，想法就是把当前 array 长度 + 1 ~ 100 的所有被 3 整除的素因数分解（去掉一些有很大因数的），然后手动试图片的宽和高，其中宽最为重要，高随意选一个大点的就行，最后试出来是 (139, 759, 427) （所以怎么还是 MyGo 啊😡，能不能来点 Ave Mujica （不是

```python
import numpy as np
from PIL import Image
from tqdm import trange

f = open("video.bin","rb")
y = np.fromfile(f, dtype = np.uint8)
y = np.append(y, [0] * 93)

f.close()

count = 139
h = 759 # 3 * 139
l = 427 # 7 * 61

for k in trange(count):
    image1 = Image.new("RGB",(l, h),(255,255,255))

    for i in range(h):
        for j in range(l):
            image1.putpixel((j,i),(y[3*(h*l*k+i*l+j)],y[3*(h*l*k+i*l+j)+1],y[3*(h*l*k+i*l+j)+2]))

    string = "doc\\" + str(k).rjust(3,'0') + ".jpg" # png太占容量了，区别不大，能看清图就行
    image1.save(string)
```

### analysis: 🪐 低带宽星球

这道题前后两问难度跨越过大，第二问人做傻了还是只能搞出来 100+ bytes ，哭了 第一问就随便网上找个网站压缩一下就行，或者自己写的话把所有颜色信息扔调色板里，大小至少能省 1/3 第二问虽然没做出来，但也说一下我自己的解题过程，一开始以为是个 png 压缩题，改 filter mode 啥的，但一看这个文件头大小就觉得不可能，然后就试着用 svg ，然后再 gz 一下变成 svgz ，这样搞下来可以做到 103 bytes （用 path 可能会更小，但已经没意义了，肯定到不了 50 bytes ） 当然，我后来又跟着官方 WP 搞了一下 JPEG XL 的实现，正好 49 bytes ，下面是脚本

Documented artifact:

### analysis: 🪐 低带宽星球 (command 2)

这道题前后两问难度跨越过大，第二问人做傻了还是只能搞出来 100+ bytes ，哭了 第一问就随便网上找个网站压缩一下就行，或者自己写的话把所有颜色信息扔调色板里，大小至少能省 1/3 第二问虽然没做出来，但也说一下我自己的解题过程，一开始以为是个 png 压缩题，改 filter mode 啥的，但一看这个文件头大小就觉得不可能，然后就试着用 svg ，然后再 gz 一下变成 svgz ，这样搞下来可以做到 103 bytes （用 path 可能会更小，但已经没意义了，肯定到不了 50 bytes ） 当然，我后来又跟着官方 WP 搞了一下 JPEG XL 的实现，正好 49 bytes ，下面是脚本

```python
from PIL import Image

img1 = Image.open("image.png")

b = []

c = [img1.getpixel((0,0))]

for i in range(1023):
    if(img1.getpixel((i,0)) != img1.getpixel((i+1,0))):
        b.append(i)
        c.append(img1.getpixel((i+1,0)))

s = f"""if x > {b[1]}
  if c > 1
    - Set {c[2][2]}
    if c > 0
      - Set {c[2][1]}
      - Set {c[2][0]}
  if x > {b[0]}
    if c > 1
      - Set {c[1][2]}
      if c > 0
        - Set {c[1][1]}
        - Set {c[1][0]}
    if c > 1
      - Set {c[0][2]}
      if c > 0
        - Set {c[0][1]}
        - Set {c[0][0]}"""

print(s)
```

### flag_recovery: Komm, süsser Flagge

这道题前两问迷迷糊糊就解决了，主要就是 POST 得从中间分开发两个包，然后第二问又正好可以用第一问的 payload 解决，第三问理应要通过自己写一个包实现，但计网确实不太熟，就没做了

```python
from pwn import *
from time import *

p = remote("{target_ip}", 18081)

p.send(b"PO")

sleep(1) # 我也不知道为啥得延时一会儿才能成功

p.send(b"""ST / HTTP/1.1
Host: 127.0.0.1
User-Agent: curl/7.81.0
Accept: */*
Content-Length: 100
Content-Type: application/x-www-form-urlencoded

xxxxxxxxx""".replace(b"\n",b"\r\n"))

# xxx 换成自己的 token ，实在不行可以先 nc -lvvp 80 后再 curl -X POST -d " 你自己的 token " 127.0.0.1

p.interactive()
```

### flag_recovery: 为什么要打开 /flag 😡

两问难度区分度还是很大的，后面那一问的 rust 代码约等于看不懂 第一问看到代码几乎限制了所有有用的系统函数调用，但是——我直接静态链接你不就管不着了吗，所以直接gcc --static elf.c -o elf解决 第二问理论上我是死都做不出的，但是某 hg 神秘势力在去年自己学校的校赛上也出了个类似的~~零解~~题，比赛结束后连 WP 都发我了，所以简单改一下就能开打了（呜呜不会被查重吧🥺哦我 flag 都没交，那没事了🤗） 代码就不贴了，要是以后某 hg 神秘势力还想把这道题放到什么国际赛事上，我就要被制裁了，但还是能简单解释一下打法的（其实代码和官方 WP 差不多，就是那题更难，又加了很多特异性的绕过代码） 这道题最主要的是， rust 代码查询 open 函数所打开的 path 中是否含有 flag 字样，如果有就替换成 fakeflag ，但是很容易发现这个操作完全不是原子的，那么，如果我写一个多线程程序，一直在改变这个 open 读取的 path ，让它一会儿是 "/flag"，一会儿是一个非法路径，那么有概率，一开始 rust 检测到一个非法但不带 flag 的路径，

```c
#include 

int main()
{
    char flag[1024] = "";
    FILE *fp = fopen("/flag", "r");

    fscanf(fp, "%s", flag);

    printf("%s", flag);

    return 0;
}
```

### analysis: 逆向工程不需要 F5

打开题目，发现有一个 exe 和 16 个 dll ，用 IDA F5 一下，发现重要函数都在 dll 里面（字符串也在），所以直接选择动调 调试的基本方法就是，在每个 dll 函数的调用处下个断点，然后看 dll 都干了些什么，特别是要注意，如果 dll 的函数操作了你输入的 flag ，那绝对是超关键函数 经过漫长的调试，最终得到了整体的加密逻辑，首先是验证输入是否是 "<REDACTED_FLAG>" ，括号中间有 32 个字符，然后对中间这 32 个字符进行如下操作： 1. 将输入分为每 16 字节一组，每一组乘以 0x55aa00ff * 0x55aa00ef * 0x55aa00df * 0x55aa00cf 2. 将输入分为每 8 字节一组，每一组异或 0x7a026655fd263677 3. 将输入分为每 4 字节一组，每一组乘以 0xdeadbeef * 0xdeadbeeb * 0xdeadbee7 * 0xdeadbee3 4. 将输入分为每 2 字节一组，每一组异或 0xcdec 5. 将输入分为每 1 字节一组，每一组乘以 0x21 * 0x23 * 0x25 * 0x

```cpp
#include 
#include 

using namespace std;

int main()
{
	int i = 0;
	unsigned char enc[33] = {159, 135, 215, 139, 22, 153, 45, 2, 209, 100, 59, 224, 153, 1, 222, 2, 207, 44, 30, 134, 212, 199, 191, 159, 34, 220, 31, 189, 167, 241, 142, 71, 0};
	unsigned char inv1[4] = {225, 139, 173, 151};
	unsigned short int xor1 = 0xcdec;
	unsigned int inv2[4] = {2420846607, 2912942531, 592213207, 2153739979};
	unsigned long long int xor2 = 0x7a026655fd263677;
	__uint128_t inv3[4] = {0xaf0fa4a6810cef9a, 0x4e6c3d6f66506b34, 0x81dba432baaeae1d, 0xf565a562a0927e67};
	__uint128_t inv3_2[4] = {0xa0ec54715554feff, 0x1318cc8b91112e0f, 0x64596c772419bb1f, 0x125f2591292b062f};
	for(i = 0; i < 4; i++)
	{
		inv3[i] <<= 64;
		inv3[i] += inv3_2[i];
	}
	
	for(i = 0; i < 32; i++)
	{
		for(int j = 0; j < 4; j++)
		{
			*((unsigned char*) enc + i) *= inv1[j];
		}
	}
	
	for(i = 0; i < 16; i++)
	{
		*((unsigned short int*) enc + i) ^= xor1;
	}
	
	for(i = 0; i < 8; i++)
	{
		for(int j = 0; j < 4; j++)
		{
			*((unsigned int*) enc + i) *= inv2[j];
		}
	}
	
	for(i = 0; i < 4; i++)
	{
		*((unsigned long long int*) enc + i) ^= xor2;
	}
	
	for(i = 0; i < 2; i++)
	{
		for(int j = 0; j < 4; j++)
		{
			*((__uint128_t*) enc + i) *= inv3[j];
		}
	}
	
	cout << enc << endl;
	
	return 0;
}
```

### analysis: O(1) 用户登录系统

怪怪怪的 math 题，非常 general ，这道题简单来说就是，你的输入被 hash 之后会给你一个 proof ，证明你是这个人，但是对于最后 admin 的验证，其 proof 可以是两组的，那么，如果你的 admin:xxx 的 hash 结果是个本来就能被 import 的（换句话说， hash 结果是 xxx:xxx ），那么你只要构造一个 hash(admin:xxx) + random_string 输入和一个任意的输入，记录下前一个的 proof ，然后验证时使用 admin:xxx:(randomstring + proof).hex() 就可以把这道题搞定了 爆破脚本： 交互脚本：

```python
from itertools import *
from string import *
from hashlib import sha1

for i in range(6):
    for m in product(printable, repeat = i):
        string = "".join(m).encode()
        try:
            m2 = sha1(b"admin:"+string).digest()
            m2 = m2.decode().encode()
        except:
            continue
        if(":" in m2.decode()): # 其实还可以加点其他性质帮助筛选，如冒号只有一个，如不能出现回车，如上面循环的时候字符串里就不应该有冒号，但是眼睛自己筛选其实已经完全够了
            print(string)
            print(m2.decode())
```

### analysis: O(1) 用户登录系统 (command 2)

怪怪怪的 math 题，非常 general ，这道题简单来说就是，你的输入被 hash 之后会给你一个 proof ，证明你是这个人，但是对于最后 admin 的验证，其 proof 可以是两组的，那么，如果你的 admin:xxx 的 hash 结果是个本来就能被 import 的（换句话说， hash 结果是 xxx:xxx ），那么你只要构造一个 hash(admin:xxx) + random_string 输入和一个任意的输入，记录下前一个的 proof ，然后验证时使用 admin:xxx:(randomstring + proof).hex() 就可以把这道题搞定了 爆破脚本： 交互脚本：

```python
from pwn import *

r = remote('{target_ip}', 10094)

r.recvuntil(b'Please input your token:')
r.sendline(b'xxx') # 你自己的 token please

r.recvuntil(b'Choice: ')
r.sendline(b'1')

r.recvuntil(b'> ')
r.sendline(b"'M(!}M:\xd9\xad1-\x12Z\x0bkxFODywb\x0b\x01{E\xc3\x8e\x12h?\x10\x1a_)vM`\x07\x13")

r.recvuntil(b'> ')
r.sendline(b"a:r5")

r.recvuntil(b'> ')
r.sendline(b"EOF")

r.recvuntil(b'Choice: ')
r.sendline(b'2')

r.recvuntil(b'credential: ')
r.sendline(b"admin:3zA!:77620b017b45c38e12683f101a5f29764d600713a9066653a8c707f00288f502c286e13a069fc131")

r.interactive()
```

### analysis: 黑客马拉松

这是道怪异 coppersmith 题，你需要构造出一些很容易被 coppersmith 的 e 值，才能解决这道题 第二问比第一问简单，观察你有的信息，初始 state 右移 k 位，然后 RSA 一下，再把最后的 k 位给你，需要你恢复出 RSA 加密后的那个数 观察到随着 e 的变大， k 的值不断增大直至到达 96 ，那么原题就变成了在 Zmod(n) 中一个很小的数（ 96 bits ）的 e 次方等于某个数 + 另一个小数（也是 96 bits ）左移 928 bits 现在，我们可以初步判断，这是道多元 coppersmith 了，但是多元的coppersmith 如果次数太高会求不出，所以 e 越小越好 这时，我们回想一下 RSA 的数学原理， m ^ phi == 1 (mod n) ，而 m1 % n == m2 % n 成立时， m1 % p == m2 % p 也是完全成立的，那么，只要你在 GF(p) 上进行这道题的运算，再将 phi 设为 phi(p) = p - 1 ，那取 e = phi(p) + 1 = p ，得到 s1 ^ e == s1 == (s

```python
from sage.all import *
from Crypto.Util.number import *
from pwn import *
import itertools

# next part is just the way to generate p & q

'''
for i in range(2000):
	p1 = getPrime(170)
	p2 = getPrime(171)
	p3 = getPrime(171)
	p = p1 * p2 * p3 * 2 + 1
	if(is_prime(p)):
		print(p1,p2,p3,p)
		print(int(p).bit_length()) # (p*q).bit_length() == 1024
'''

def small_roots(f, bounds, m=1, d=None):
        if not d:
                d = f.degree()

 
        R = f.base_ring()
        N = R.cardinality()
        
        f /= f.coefficients().pop(0)
        f = f.change_ring(ZZ)
 
        G = Sequence([], f.parent())
        for i in range(m+1):
                base = N**(m-i) * f**i
                for shifts in itertools.product(range(d), repeat=f.nvariables()):
                        g = base * prod(map(power, f.variables(), shifts))
                        G.append(g)
 
        B, monomials = G.coefficient_matrix()
        monomials = vector(monomials)
 
        factors = [monomial(*bounds) for monomial in monomials]
        for i, factor in enumerate(factors):
                B.rescale_col(i, factor)
 
        B = B.dense_matrix().LLL()
 
        B = B.change_ring(QQ)
        for i, factor in enumerate(factors):
                B.rescale_col(i, 1/factor)
 
        H = Sequence([], f.parent().change_ring(QQ))
        for h in filter(None, B*monomials):
                H.append(h)
                I = H.ideal()
                if I.dimension() == -1:
                        H.pop()
                elif I.dimension() == 0:
                        roots = []
                        for root in I.variety(ring=ZZ):
                                root = tuple(R(root[var]) for var in f.variables())
                                roots.append(root)
                        return roots
        return []

p = 9345707135473880257397515168014642476209631754108851869336461459739860365464563827967949978342243899361191145352946697702798337802409382340920404905642299
q = 12975894787431199133860658153776567052916862714784491842629595923905660323478439739473027588352307196452529632975236981166932043244393760963808314428195783
p1 = 1083503532661116006537671281143524927216959271534297
q1 = 1264243820760157797189849829870706572015984449859181

P = PolynomialRing(GF(p), "x, y")
x, y = P.gens()

# the second challenge

r = remote('{target_ip}', 20230)

r.recvuntil(b'token:')

r.sendline(b'xxx') # token token token

r.recvuntil(b'p: ')
r.sendline(str(p).encode())
r.recvuntil(b'q: ')
r.sendline(str(q).encode())
r.recvuntil(b'p-1: ')
r.sendline(str(p1).encode())
r.recvuntil(b'q-1: ')
r.sendline(str(q1).encode())
r.recvuntil(b'e: ')
r.sendline(str(p).encode())
r.recvuntil(b'mission: ')
r.sendline(b'2')

c2 = eval(r.recvuntil(b'\n'))[0]

print(c2)

f = x - (2 ** 928) * y - c2
root = small_roots(f, (2 ** 96, 2 ** 96), m = 1, d = 3)
print(root)

message = (2 ** 928) * int(root[0][1]) + c2

print(message)

r.sendline(str(message).encode())

print(r.recvline().decode())

r.close()
```

### analysis: 黑客马拉松 (command 2)

这是道怪异 coppersmith 题，你需要构造出一些很容易被 coppersmith 的 e 值，才能解决这道题 第二问比第一问简单，观察你有的信息，初始 state 右移 k 位，然后 RSA 一下，再把最后的 k 位给你，需要你恢复出 RSA 加密后的那个数 观察到随着 e 的变大， k 的值不断增大直至到达 96 ，那么原题就变成了在 Zmod(n) 中一个很小的数（ 96 bits ）的 e 次方等于某个数 + 另一个小数（也是 96 bits ）左移 928 bits 现在，我们可以初步判断，这是道多元 coppersmith 了，但是多元的coppersmith 如果次数太高会求不出，所以 e 越小越好 这时，我们回想一下 RSA 的数学原理， m ^ phi == 1 (mod n) ，而 m1 % n == m2 % n 成立时， m1 % p == m2 % p 也是完全成立的，那么，只要你在 GF(p) 上进行这道题的运算，再将 phi 设为 phi(p) = p - 1 ，那取 e = phi(p) + 1 = p ，得到 s1 ^ e == s1 == (s

```python
from sage.all import *
from Crypto.Util.number import *
from pwn import *
import itertools

# next part is just the way to generate p & q

'''
for i in range(2000):
	p1 = getPrime(170)
	p2 = getPrime(171)
	p3 = getPrime(171)
	p = p1 * p2 * p3 * 2 + 1
	if(is_prime(p)):
		print(p1,p2,p3,p)
		print(int(p).bit_length()) # (p*q).bit_length() == 1024
'''

def small_roots(f, bounds, m=1, d=None):
        if not d:
                d = f.degree()

 
        R = f.base_ring()
        N = R.cardinality()
        
        f /= f.coefficients().pop(0)
        f = f.change_ring(ZZ)
 
        G = Sequence([], f.parent())
        for i in range(m+1):
                base = N**(m-i) * f**i
                for shifts in itertools.product(range(d), repeat=f.nvariables()):
                        g = base * prod(map(power, f.variables(), shifts))
                        G.append(g)
 
        B, monomials = G.coefficient_matrix()
        monomials = vector(monomials)
 
        factors = [monomial(*bounds) for monomial in monomials]
        for i, factor in enumerate(factors):
                B.rescale_col(i, factor)
 
        B = B.dense_matrix().LLL()
 
        B = B.change_ring(QQ)
        for i, factor in enumerate(factors):
                B.rescale_col(i, 1/factor)
 
        H = Sequence([], f.parent().change_ring(QQ))
        for h in filter(None, B*monomials):
                H.append(h)
                I = H.ideal()
                if I.dimension() == -1:
                        H.pop()
                elif I.dimension() == 0:
                        roots = []
                        for root in I.variety(ring=ZZ):
                                root = tuple(R(root[var]) for var in f.variables())
                                roots.append(root)
                        return roots
        return []

p = 9345707135473880257397515168014642476209631754108851869336461459739860365464563827967949978342243899361191145352946697702798337802409382340920404905642299
q = 12975894787431199133860658153776567052916862714784491842629595923905660323478439739473027588352307196452529632975236981166932043244393760963808314428195783
p1 = 1083503532661116006537671281143524927216959271534297
q1 = 1264243820760157797189849829870706572015984449859181

P = PolynomialRing(GF(p), "x, y")
x, y = P.gens()

# the first challenge

r = remote('{target_ip}', 20230)

r.recvuntil(b'token:')

r.sendline(b'xxx') # token token token

r.recvuntil(b'p: ')
r.sendline(str(p).encode())
r.recvuntil(b'q: ')
r.sendline(str(q).encode())
r.recvuntil(b'p-1: ')
r.sendline(str(p1).encode())
r.recvuntil(b'q-1: ')
r.sendline(str(q1).encode())
r.recvuntil(b'e: ')
r.sendline(str(p + 2).encode())
r.recvuntil(b'mission: ')
r.sendline(b'1')

m1, m2 = eval(r.recvuntil(b'\n'))[-2:]

print(m1, m2)

f = ((2 ** 928) * x + m1) ** 3 - ((2 ** 928) * y + m2)
root = small_roots(f, (2 ** 96, 2 ** 96), m = 2, d = 4)
print(root)

message = (2 ** 928) * int(root[0][1]) + m2

print(message)

r.sendline(str(message).encode())

print(r.recvline().decode())

r.close()
```

## Source

- Repository: `USTC-Hackergame/hackergame2023-writeups`
- Path: `players/das_schloss/hg.md`
- Commit: `8e142735f69af817f0ce323fac6dfc576dd8f8ef`
- URL: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/das_schloss/hg.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
