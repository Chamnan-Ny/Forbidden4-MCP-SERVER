# Noxylva

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C020C64640BB4C81`
> Repository: USTC-Hackergame/hackergame2024-writeups
> Original path: players/Noxylva/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/players/Noxylva/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

让我们说……各种语言，开始今年的冒险！ 提示：完成题目遇到困难？你可以参考 2018 年签到题题解、2019 年签到题题解、2020 年签到题题解、2021 年签到题题解、2022 年签到题题解 和 2023 年签到题题解。 提交后观察到地址栏参数 ?pass=false ，修改为true即可得到flag。

## Concept

让我们说……各种语言，开始今年的冒险！ 提示：完成题目遇到困难？你可以参考 2018 年签到题题解、2019 年签到题题解、2020 年签到题题解、2021 年签到题题解、2022 年签到题题解 和 2023 年签到题题解。 提交后观察到地址栏参数 ?pass=false ，修改为true即可得到flag。

## Objective

Reproduce the documented solution for Noxylva and recover the flag.

## Prerequisites

- 1. you must come from USTC; 2. you must be interested in security!

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 喜欢做签到的 CTFer 你们好呀
- 喜欢做签到的 CTFer 你们好呀 (command 2)
- 比大小王
- 不宽的宽字符

## Tools

netcat, python, file, docker

## Phases

### analysis: 喜欢做签到的 CTFer 你们好呀

喜欢做签到的 CTFer 你们好呀，我是一道更典型的 checkin：有两个 flag 就藏在中国科学技术大学校内 CTF 战队的招新主页里。 逐个尝试招新主页中可用的命令发现 由此获取到第一个flag。 观察到hidden files，尝试cat .flag得到flag

```bash
ctfer@ustc-nebula:$ ~ env
PWD=<REDACTED_SECRET>
ARCH=loong-arch
NAME=Nebula-Dedicated-High-Performance-Workstation
OS=NixOS❄️
FLAG=<REDACTED_FLAG>
REQUIREMENTS=1. you must come from USTC; 2. you must be interested in security!
```

### analysis: 喜欢做签到的 CTFer 你们好呀 (command 2)

喜欢做签到的 CTFer 你们好呀，我是一道更典型的 checkin：有两个 flag 就藏在中国科学技术大学校内 CTF 战队的招新主页里。 逐个尝试招新主页中可用的命令发现 由此获取到第一个flag。 观察到hidden files，尝试cat .flag得到flag

```bash
ctfer@ustc-nebula:$ ~ cat
file not found, maybe you can consider about Members / Awards / hidden files
```

### analysis: 比大小王

「小孩哥，你干了什么？竟然能一边原崩绝鸣舟，一边农瓦 CSGO。你不去做作业，我等如何排位上分？」 小孩哥不禁莞尔，淡然道：「很简单，做完口算题，拿下比大小王，家长不就让我玩游戏了？」 说罢，小孩哥的气息终于不再掩饰，一百道题，十秒速通。 在这场巅峰对决中，你能否逆风翻盘狙击小孩哥，捍卫我方尊严，成为新一代的「比大小王」？！ 直接伪造请求即可。 获得flag

```javascript
submit(state.values.map(([a, b]) = >(a > b ? '>': '<')));
```

### analysis: 不宽的宽字符

A 同学决定让他设计的 Windows 程序更加「国际化」一些，首先要做的就是读写各种语言写下的文件名。于是他放弃 C 语言中的 char，转而使用宽字符 wchar_t，显然这是一个国际化的好主意。 经过一番思考，他写出了下面这样的代码，用来读入文件名： C++ // Read the filename std::wstring filename; std::getline(std::wcin, filename); 转换后要怎么打开文件呢？小 A 使用了 C++ 最常见的写法： C++ // Create the file object and open the file specified std::wifstream f(filename); 可惜的是，某些版本的 C++ 编译器以及其自带的头文件中，文件名是 char 类型的，因此这并不正确。这时候小 A 灵光一闪，欸🤓👆，我为什么不做一个转换呢？于是： C++ std::wifstream f((char*)filename); 随便找了一个文件名测试过无误后，小 A 对自己的方案非常自信，大胆的在各个地方复用这段代码。然而

```python
sock.sendall(binascii.unhexlify(''.join(f'{ord(c):02x}' for c in "Z:\\theflag\0f")).decode('utf-16le').encode('utf-8')))
```

### analysis: PaoluGPT

在大语言模型时代，几乎每个人都在和大语言模型聊天。小 Q 也想找一个方便使用的 GPT 服务，所以在熟人推荐下，他注册了某个 GPT 服务，并且付了几块钱。只是出乎小 Q 意料的是，他才用了几天，服务商就跑路了！跑路的同时，服务商还公开了一些用户的聊天记录。小 Q 看着这些聊天记录，突然发现里面好像有 flag…… 注意到main.py存在SQL注入

```python
@app.route("/view")
def view():
    conversation_id = request.args.get("conversation_id")
    results = execute_query(f"select title, contents from messages where id = '{conversation_id}'")
```

### analysis: 强大的正则表达式

从小 Q 开始写代码以来，他在无数的项目、帖子中看到各种神秘的字符串，听人推荐过，这就是传说中万能的正则表达式。本着能摆烂就绝不努力的原则，小 Q 从来没想过了解这门高雅艺术，遇到不懂的正则表达式就通通丢给 LLM 嘛，他这样想到。不过夜深人静的时候，小 Q 也时常在纠结写这么多 switch-case 到底是为了什么。 终于在一个不眠夜，小 Q 一口气看完了正则表达式的教程。哈？原来这么简单？小 Q 并两分钟写完了自测题目，看着教程剩下的目录，「分组」、「贪婪」、「前瞻」，正则表达式也不过如此嘛，他心想，也就做一些邮箱匹配之类的简单任务罢了。 正当他还沉浸在「不过如此」的幻想中，他刷到了那个关于正则表达式的古老而又神秘的传说： 「正则表达式可以用来计算取模和 CRC 校验……」 第一小题要求匹配能被16整除的十进制数。注意到16是10000的因子故只需判断后四位即可（事实上还要考虑位数小于5的情况……但看了看这测试点范围像是极小概率的（一开始的时候没考虑也给过了就是）。 第二小题通解

Documented artifact:
divBy :: Int -> String
divBy n = 
    let rep :: Int -> String -> String
        rep x s = concat $ replicate x s
        red :: Int -> Int -> (Int, Int)
        red x e
            | x `mod` 2 == 0 = red (x `div` 2) (e + 1)
            | otherwise = (e, x)
        genM :: Int -> [[String]]
        genM x = 
            let base = [[ if j == (i * 2) `mod` x then "0" else 
                          if j == (i * 2 + 1) `mod` x then "1" else ""
                        | j  Int -> [[String]]
        modM m x = foldl updM m [1..x - 2]
          where
            updM m k = 
                let inBuf = [if m !! i !! k /= "" then m !! i !! k else "" | i <- [0..x-1]]
                    outBuf = [if m !! k !! i /= "" then m !! k !! i else "" | i <- [0..x-1]]
                    newM = [[ if inBuf !! i /= "" && outBuf !! j /= ""

### analysis: 强大的正则表达式 (command 2)

从小 Q 开始写代码以来，他在无数的项目、帖子中看到各种神秘的字符串，听人推荐过，这就是传说中万能的正则表达式。本着能摆烂就绝不努力的原则，小 Q 从来没想过了解这门高雅艺术，遇到不懂的正则表达式就通通丢给 LLM 嘛，他这样想到。不过夜深人静的时候，小 Q 也时常在纠结写这么多 switch-case 到底是为了什么。 终于在一个不眠夜，小 Q 一口气看完了正则表达式的教程。哈？原来这么简单？小 Q 并两分钟写完了自测题目，看着教程剩下的目录，「分组」、「贪婪」、「前瞻」，正则表达式也不过如此嘛，他心想，也就做一些邮箱匹配之类的简单任务罢了。 正当他还沉浸在「不过如此」的幻想中，他刷到了那个关于正则表达式的古老而又神秘的传说： 「正则表达式可以用来计算取模和 CRC 校验……」 第一小题要求匹配能被16整除的十进制数。注意到16是10000的因子故只需判断后四位即可（事实上还要考虑位数小于5的情况……但看了看这测试点范围像是极小概率的（一开始的时候没考虑也给过了就是）。 第二小题通解

Documented artifact:
| 0 1 2 3 4 5 6 7 8 9
---+---------------------
 0 | 1 2 7 4 6 5 0 3 4 7
 1 | 3 0 5 6 4 7 2 1 6 5
 2 | 5 6 3 0 2 1 4 7 0 3
 3 | 7 4 1 2 0 3 6 5 2 1
 4 | 2 1 4 7 5 6 3 0 7 4
 5 | 0 3 6 5 7 4 1 2 5 6
 6 | 6 5 0 3 1 2 7 4 3 0
 7 | 4 7 2 1 3 0 5 6 1 2

### analysis: 优雅的不等式

注意到 $e^2 - 7 = \int_0^1 (1 - x)^2 \cdot 4x^2 \cdot e^{2x} \, dx > 0$ 你的数学分析助教又在群里发这些奇怪的东西，「注意力惊人」，你随手在群里吐槽了一句。 不过，也许可以通过技术手段弥补你涣散的注意力。 你需要用优雅的方式来证明$\pi$大于等于一个有理数$p/q$。 具体来说就是只使用整数和加减乘除幂运算构造一个简单函数$f(x)$，使得这个函数在$[0,1]$区间上取值均大于等于$0$，并且$f(x)$在$[0,1]$区间上的定积分（显然大于等于 $0$）刚好等于$\pi−p/q$。 给定题目（证明$\pi\geq p/q$），你提交的证明只需要包含函数$f(x)$。 要优雅：函数字符串有长度限制， 要显然：SymPy 能够快速计算这个函数的定积分，并验证 [0,1][0,1] 上的非负性。 注：解决这道题不需要使用商业软件，只使用 SymPy 也是可以的。 Difficulty 0 根据源码的注释可得4*((1-x2)(1/2)-(1-x))（显然答案不唯一） 之后的步骤需要注意到 $$\int_0^1 x^{78

```python
from fractions import Fraction
def getF(p,q):
    m = Fraction(int(p), int(q))
    b = Fraction(1, 137438953472)
    c = a = Fraction(12702017057304773637600400329538302671111625193117519120647999767039956074856199, 4420404991046096260488159559680) - 914662256513837082275536953453190824555479446800 * m
    return f"x**78*(1-x)**78*({a}+{b}*x+{c}*x*x)/(1+x*x)"
```

### analysis: 看不见的彼方：交换空间

两年过去了，今年，Alice 和 Bob 再次来到了 Hackergame 的赛场上。这一次，他们需要在各自的 chroot(2) 的限制下，将自己手头 tmpfs 里面（比较大的）文件交给对方。 好消息是，这次没有额外的 seccomp(2) 限制，但是，他们所处的容器环境的 rootfs 是只读的，并且内存也是有限的，所以如果再复制一份的话，整个容器就会被杀死。Alice 和 Bob 希望请你帮助他们解决这个难题。 对于本题的第一小题，两个文件（/home/pwn/A/space/file 和 /home/pwn/B/space/file）大小均为 128 MiB。你需要在你的程序运行完成后使两者的内容互换。 对于本题的第二小题，Alice 有一个 128 MiB 的文件（/home/pwn/A/space/file），Bob 有两个 64 MiB 的文件（/home/pwn/B/space/file1 和 /home/pwn/B/space/file2）。你需要在你的程序运行完成后实现（原始文件 -> 交换后的文件）： /home/pwn/A/space/file -> /hom

```c
#include 
#include 
#include 
#include 
#include 
#define PRT 12345
#define BUF 1024
void err(const char *msg) {
    perror(msg);
    exit(1);
}
void snd(int sfd, const char *pth) {
    char buf[BUF];
    FILE *f = fopen(pth, "rb");
    if (f == NULL) {
        err("Error opening file");
    }
    size_t n;
    while ((n = fread(buf, 1, BUF, f)) > 0) {
        if (write(sfd, buf, n)  0) {
        char fb[BUF];
        size_t rd = fread(fb, 1, n, f);
        for (size_t i = 0; i < n; i++) {
            buf[i] ^= fb[i];
        }

        fseek(f, -rd, SEEK_CUR);
        fwrite(buf, 1, n, f);
    }
    fclose(f);
}
int main() {
    int sfd;
    struct sockaddr_in srv;
    sfd = socket(AF_INET, SOCK_STREAM, 0);
    if (sfd < 0) {
        err("Error opening socket");
    }
    srv.sin_family = AF_INET;
    srv.sin_port = htons(PRT);
    srv.sin_addr.s_addr = INADDR_ANY;
    while (connect(sfd, (struct sockaddr *)&srv, sizeof(srv)) < 0) {
        sleep(1);
    }
    snd(sfd, "/space/file");
    rcv_xor(sfd, "/space/file");
    close(sfd);
    sfd = socket(AF_INET, SOCK_STREAM, 0);
    if (sfd < 0) {
        err("Error opening socket");
    }
    while (connect(sfd, (struct sockaddr *)&srv, sizeof(srv)) < 0) {
        sleep(1);
    }
    snd(sfd, "/space/file");
    close(sfd);
    return 0;
}
```

### analysis: 看不见的彼方：交换空间 (command 2)

两年过去了，今年，Alice 和 Bob 再次来到了 Hackergame 的赛场上。这一次，他们需要在各自的 chroot(2) 的限制下，将自己手头 tmpfs 里面（比较大的）文件交给对方。 好消息是，这次没有额外的 seccomp(2) 限制，但是，他们所处的容器环境的 rootfs 是只读的，并且内存也是有限的，所以如果再复制一份的话，整个容器就会被杀死。Alice 和 Bob 希望请你帮助他们解决这个难题。 对于本题的第一小题，两个文件（/home/pwn/A/space/file 和 /home/pwn/B/space/file）大小均为 128 MiB。你需要在你的程序运行完成后使两者的内容互换。 对于本题的第二小题，Alice 有一个 128 MiB 的文件（/home/pwn/A/space/file），Bob 有两个 64 MiB 的文件（/home/pwn/B/space/file1 和 /home/pwn/B/space/file2）。你需要在你的程序运行完成后实现（原始文件 -> 交换后的文件）： /home/pwn/A/space/file -> /hom

```c
#include 
#include 
#include 
#include 
#include 
#define PRT 12345
#define BKL 1
#define BUF 1024
void err(const char *msg) {
    perror(msg);
    exit(1);
}
void rcv_xor(int sfd, const char *pth) {
    char buf[BUF];
    FILE *f = fopen(pth, "r+b");
    if (f == NULL) {
        err("Error opening file for updating");
    }
    size_t n;
    while ((n = read(sfd, buf, BUF)) > 0) {
        char fb[BUF];
        size_t rd = fread(fb, 1, n, f);

        for (size_t i = 0; i  0) {
        if (write(sfd, buf, n) < 0) {
            err("Error writing to socket");
        }
    }
    fclose(f);
    shutdown(sfd, SHUT_WR);
}
int main() {
    int sfd, nsf;
    struct sockaddr_in srv, cli;
    socklen_t cln;
    sfd = socket(AF_INET, SOCK_STREAM, 0);
    if (sfd < 0) {
        err("Error opening socket");
    }
    srv.sin_family = AF_INET;
    srv.sin_port = htons(PRT);
    srv.sin_addr.s_addr = INADDR_ANY;
    if (bind(sfd, (struct sockaddr *)&srv, sizeof(srv)) < 0) {
        err("Binding failed");
    }
    listen(sfd, BKL);
    cln = sizeof(cli);
    nsf = accept(sfd, (struct sockaddr *)&cli, &cln);
    if (nsf < 0) {
        err("Error accepting connection");
    }
    rcv_xor(nsf, "/space/file");
    snd(nsf, "/space/file");
    close(nsf);
    nsf = accept(sfd, (struct sockaddr *)&cli, &cln);
    if (nsf < 0) {
        err("Error accepting connection");
    }
    rcv_xor(nsf, "/space/file");
    close(nsf);
    close(sfd);
    return 0;
}
```

### analysis: 链上转账助手

以下内容包含 AI 辅助创作 作为一名优秀的区块链开发者，你总是相信技术的力量。当你写出那个用于批量转账的智能合约时，内心充满了自豪——这将是一个完美的作品，将会帮助无数人省去逐笔转账的烦恼。 然而事情并没有那么简单。 第一次部署时，你发现有人在合约中设下了陷阱，只要你试图转账就会被残忍地拒绝。 「这算什么？」你不屑一顾，很快写出了新版本的合约：「现在即使有转账失败，其他地址也能正常收到款项」。 但你错了。那些神秘的地址们仿佛商量好了一般，用各种匪夷所思的方式阻挠你的转账，让你的合约陷入窘境。 在经历了无数次失败后，你终于明白：在区块链的世界里，每一个看似简单的转账，都可能隐藏着一个精心设计的陷阱。而现在，你必须找出这些陷阱背后的真相。 AI 辅助创作部分结束 flag1简单返回异常即可

Documented artifact:
pragma solidity ^0.8.0;
contract flag1 {
    receive() external payable {
        revert();
    }
}

### analysis: 链上转账助手 (command 2)

以下内容包含 AI 辅助创作 作为一名优秀的区块链开发者，你总是相信技术的力量。当你写出那个用于批量转账的智能合约时，内心充满了自豪——这将是一个完美的作品，将会帮助无数人省去逐笔转账的烦恼。 然而事情并没有那么简单。 第一次部署时，你发现有人在合约中设下了陷阱，只要你试图转账就会被残忍地拒绝。 「这算什么？」你不屑一顾，很快写出了新版本的合约：「现在即使有转账失败，其他地址也能正常收到款项」。 但你错了。那些神秘的地址们仿佛商量好了一般，用各种匪夷所思的方式阻挠你的转账，让你的合约陷入窘境。 在经历了无数次失败后，你终于明白：在区块链的世界里，每一个看似简单的转账，都可能隐藏着一个精心设计的陷阱。而现在，你必须找出这些陷阱背后的真相。 AI 辅助创作部分结束 flag1简单返回异常即可

Documented artifact:
pragma solidity ^0.8.0;
contract flag2 {
    fallback() external payable {
        while (true) {}
    }
}

## Source

- Repository: `USTC-Hackergame/hackergame2024-writeups`
- Path: `players/Noxylva/README.md`
- Commit: `deb6fa3f906e2d0e905f5de5b12757d89f54f812`
- URL: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/players/Noxylva/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
