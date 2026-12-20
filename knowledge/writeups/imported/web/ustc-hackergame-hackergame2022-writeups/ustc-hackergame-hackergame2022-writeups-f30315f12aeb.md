# 前言

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-74D903F45AE3BB0E`
> Repository: USTC-Hackergame/hackergame2022-writeups
> Original path: players/courier/HackerGame-2022-WP.md
> Source: https://github.com/USTC-Hackergame/hackergame2022-writeups/blob/8dd02cd4a1e1208d9e6e2c2c84953ef85845af07/players/courier/HackerGame-2022-WP.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xxe`
**Platform:** Unknown
**Difficulty:** 

## Description

后端禁用了\write18，编译遇到错误直接退出，一点头绪都没有，卡了很久 终于在搜遍全网后找到一篇文章 本来想试一下看能不能通过写入文件来进一步利用但通过\<REDACTED_FLAG>发现每次请求时后端都是新开了一个容器。。。

## Concept

后端禁用了\write18，编译遇到错误直接退出，一点头绪都没有，卡了很久 终于在搜遍全网后找到一篇文章 本来想试一下看能不能通过写入文件来进一步利用但通过\<REDACTED_FLAG>发现每次请求时后端都是新开了一个容器。。。

## Objective

Reproduce the documented solution for 前言 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Xcaptcha
- 微积分计算小练习
- 安全的在线测评 - 无法AC的题目
- 光与影

## Tools

python, pwntools, file, exiftool

## Phases

### analysis: Xcaptcha

企图挑战心算极限以及手速极限但宣告失败后编写脚本

```python
import requests
from lxml import etree

url1 = "http://{target_ip}:10047/?token="
url2 = "http://{target_ip}:10047/xcaptcha"

# 首先利用token访问题目，会获得一个Cookie，用于身份验证
respon1 = requests.get(url1, allow_redirects=False)
headers = {
    "Cookie": respon1.headers["Set-Cookie"][:-18]
}

# 访问Captcha界面
respon2 = requests.get(url2, headers=headers)
origin_captcha_list = etree.HTML(respon2.text).xpath("//label/text()")
captcha_list = [ i[:-6] for i in origin_captcha_list]
result_list = [eval(i) for i in captcha_list]
result_dict = {"captcha1" : result_list[0], "captcha2" : result_list[1], "captcha3" : result_list[2],}

# 每次访问Captcha界面都会生成一个新的Cookie，POST提交时需要使用新的Cookie
headers = {
    "Cookie": respon2.headers["Set-Cookie"][:-18]
}

respon2 = requests.post(url2, headers=headers, data=result_dict)
print(respon2.text)
print(result_dict)
```

### analysis: 微积分计算小练习

企图挑战五题微积分计算满分但宣告失败后查看网页源码 将GET请求参数result的值base64解码后通过innerHTML插入，妥妥的XSS啊（实际上是研究了半天bot源码无果后才看网页源码的。。。） 刚开始企图外带cookie，但是发现一旦访问自己的服务器程序就被Kill了 首先猜测后端可能添加了标签过滤，或者根本无法解析标签，但是经过测试后发现应该是题目环境无法访问外网 但注意最后会输出姓名以及成绩信息，因此直接将cookie填充到在score中 123: base64加URL编码后 其他两道Web题看到解出来的只有十几人，那就不打扰了🏳

Documented artifact:
MTIzOjxpbWcgc3JjPTEgb25lcnJvcj0iZG9jdW1lbnQuZ2V0RWxlbWVudEJ5SWQoJ3Njb3JlJykuaW5uZXJIVE1MPWRvY3VtZW50LmNvb2tpZTsiPg%3D%3D

### analysis: 安全的在线测评 - 无法AC的题目

虽然查看源码时发现创建文件夹时指定了权限700且运行时切换了用户，但是还是可以直接读取./data/static.in与./data/static.out，猜测是容器运行时./data文件夹以及./data/static.in和./data/static.out已经存在且权限为755，所以能够读取。看了WP后发现预期解是用include包含进来，所以这题解法算是出题人疏漏导致的非预期解 一些想法 观察源码，可以看到不同的情况下的OJ系统的输出是不同的，假如程序的返回值不是0则输出RE，如果返回值是0但答案错误则输出WA，因此应该可以通过控制自己的程序的返回值，利用类似SQL盲注的原理来获得系统内其他有权限访问的文件的内容

```c
#include 
#include 
#include 

int main()
{
    FILE *fp = NULL;
    char buff1[400];
    char buff2[400];
    char buff3[400];
    memset(buff1,0,sizeof(buff1));
    memset(buff2,0,sizeof(buff2));
    memset(buff3,0,sizeof(buff3));
    if ((fp = fopen("./data/static.out","r")) == NULL)
    {
        return 1;
    }
    else
    {
        fgets(buff1, 400, fp);
        fgets(buff2, 400, fp);
        fgets(buff3, 400, fp);
        printf("%s", buff1);
        printf("%s", buff2);
    }
}
```

### analysis: 光与影

一打开还以为电脑宕机了 查看源代码发现使用了5个JS文件，没有其他与后端的交互，因此Flag就藏在前端代码中 试图调整画面质量为最低来拯救核显但发现没什么用 本来以为Flag躲在后面，调整相机角度后发现根本没有（跟我玩阴的是吧！） 只能再审代码，fragment-shader.js文件是片段着色器程序，此WebGL的主要绘图功能在这个文件中，经观察，t1SDF函数很是独特 该函数有三个类似函数以及一个t5SDF函数，且在其他函数内同时被调用，不同点在于调用mk_trans时第一个参数不同，应该是将Flag的后面的三部分内容的延X轴进行了平移，最后调用了t5SDF将剩余部分包裹了起来 因此修改代码

Documented artifact:
float t1 = t1SDF(pTO.xyz);
float t2 = t2SDF((mk_trans(-45.0, 0.0, 0.0) * pTO).xyz);
float t3 = t3SDF((mk_trans(-80.0, 0.0, 0.0) * pTO).xyz);
float t4 = t4SDF((mk_trans(-106.0, 0.0, 0.0) * pTO).xyz);

float tmin = min(min(min(t1, t2), t3), t4);

### analysis: 第一问

虽然把Z盘的磁盘映射删除了，但是试了一下，竟然还是能够直接读取Linux根目录的文件？

```c
#include 
#include 

int main()
{
    FILE *fp = NULL;
    if ((fp = fopen("./flag1","r")) == NULL)
    {
        printf("%s","wrong");
        return 1;
    }
    else
    {
        printf("%s","yes");
        char buff[100];
        fgets(buff, 100, fp);
        printf("%s",buff);
        return 0;
    }
}
```

### analysis: 火眼金睛的小 E - 有手就行

题目提示了用bindiff，不用白不用（用了还是没做出来🙄） 由于只有两道题目，且根据dry run的结果两个函数的地址很接近，因此💣× 1

```python
from pwn import *

# context.log_level="debug"
first = ["your first list of addresses"]
second = ["your second list of addresses"]

host = "{target_ip}"
port = "12400"

for i in first:
    for j in second:
        try :
            io = remote(host, port)
            io.recvuntil(b"token: ")
            io.sendline(b"")
            io.recvuntil(b"3. Easy\n")
            io.sendline(b"1")
            io.recvuntil(b"(y/N)\n")
            io.sendline(b"n")
            io.recvuntil(b"timestamp: ")
            io.sendline(b"1666973233")
            io.recvuntil(b"(in hex): \n")
            io.sendline(i.encode())
            io.recvuntil(b"(in hex): \n")
            io.sendline(j.encode())
            print(io.recv())
            io.close()
            time.sleep(5)
        except EOFError as e:
            print(i)
            print(j)
            time.sleep(5)
```

### analysis: 蒙特卡罗轮盘赌

猜对种子即可，💣× 2 Windows下time函数得到的是北京时间，而容器内是UTC，且在本地容器内测试时clock()结果约为500，因此爆破范围1000，为了模拟题目环境在容器内编译运行

```c
#include 
#include 
#include 
#include 

double rand01()
{
    return (double)rand() / RAND_MAX;
}

int main()
{
    // disable buffering
    setvbuf(stdin, NULL, _IONBF, 0);
    setvbuf(stdout, NULL, _IONBF, 0);
    setvbuf(stderr, NULL, _IONBF, 0);
    // printf("%ld\n", clock());
    // printf("%ld\n", (unsigned)time(0));

    time_t t = (unsigned)time(0);
    FILE *fp;
    fp = fopen("file.txt", "w");

    for (int k = -5; k <= 1000; k++)
    {
        srand(t + k);
        for (int i = 0; i < 5; i++)
        {
            int M = 0;
            int N = 400000;
            for (int j = 0; j < N; j++)
            {
                double x = rand01();
                double y = rand01();
                if (x * x + y * y < 1)
                    M++;
            }
            double pi = (double)M / N * 4;
            fprintf(fp, "%1.5f\n", pi);
        }
        fprintf(fp, "========================%d\n", k);
    }
    return 0;
}
```

## Source

- Repository: `USTC-Hackergame/hackergame2022-writeups`
- Path: `players/courier/HackerGame-2022-WP.md`
- Commit: `8dd02cd4a1e1208d9e6e2c2c84953ef85845af07`
- URL: https://github.com/USTC-Hackergame/hackergame2022-writeups/blob/8dd02cd4a1e1208d9e6e2c2c84953ef85845af07/players/courier/HackerGame-2022-WP.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
