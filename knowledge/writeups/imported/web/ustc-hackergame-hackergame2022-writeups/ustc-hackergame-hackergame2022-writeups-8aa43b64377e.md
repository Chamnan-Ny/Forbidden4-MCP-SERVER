# 签到

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0CA1AF123A3553BC`
> Repository: USTC-Hackergame/hackergame2022-writeups
> Original path: players/zqm/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2022-writeups/blob/8dd02cd4a1e1208d9e6e2c2c84953ef85845af07/players/zqm/README.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** Unknown
**Difficulty:** 

## Description

下载后用 VS Code 打开，搜索 flag 相应关键词，发现在 user/.config/Code/User/History/2f23f721/DUGV.c 内有第一个 flag。 其实就是用 VSCode 的全局搜索， ~~不过这也提醒我们 VSCode 的缓存文件也是有泄露隐私的风险的（~~

## Concept

下载后用 VS Code 打开，搜索 flag 相应关键词，发现在 user/.config/Code/User/History/2f23f721/DUGV.c 内有第一个 flag。 其实就是用 VSCode 的全局搜索， ~~不过这也提醒我们 VSCode 的缓存文件也是有泄露隐私的风险的（~~

## Objective

Reproduce the documented solution for 签到 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- RClone
- 社工入门
- 无法 AC 的题目
- flag1

## Tools

python, file, git, docker

## Phases

### analysis: RClone

同第一问，全局搜索 flag 相应关键词，发现 rclone.conf 文件内标有 flag 相应数据，一开始我以为是要连这个服务器用密码同步文件来着，但是里面的内容是： 很明显 ftp.example.com 没法连，文件内也没找到其他可以连接的地址， 尝试使用 base64 之类的解密，未果。 于是目标着眼在这个密码怎么解密上来。（主要是我之前并没有用过 RClone）。 搜索 Rclone password crypt 等相关信息。发现官方文档的说明（https://rclone.org/commands/rclone_obscure/ ） 以及官方论坛的讨论（https://forum.rclone.org/t/rclone-obscure-password-what-does-it-do/12692 ）。 In the rclone config file, human-readable passwords are obscured. Obscuring them is done by encrypting them and writing them out in base6

**Expected:** [flag2]
type = ftp
host = ftp.example.com
user = user
pass = tqqTq4tmQRDZ0sT_leJr7-WtCiHVXSMrVN49dWELPH1uce-5DPiuDtjBUN3EI38zvewgN5JaZqAirNnLlsQ
...
rclone reveal tqqTq4tmQRDZ0sT_leJr7-WtCiHVXSMrVN49dWELPH1uce-5DPiuDtjBUN3EI38zvewgN5JaZqAirNnLlsQ

### analysis: 社工入门

首先对外面很明显的建筑进行谷歌识图。 可以发现是日本的千叶海洋球场（ZOZO Marine Stadium）。或者直接放大图片可以看到前面这个英文，一搜就搜到了。 酒店 请写出拍照人所在地点的邮政编码 使用地图在上面地点附近搜索 hotel 关键词，根据拍摄角度位置推算。可以选出好几个备选的酒店。 例如：APA HOTEL& RESORT TOKYO BAY MAKUHARI，可以看到邮政编码为 2610021。附近符合角度的酒店大部分都是这个编码。 其他有不同的后面我选择了使用脚本枚举。 照片窗户上反射出了拍照人的手机。那么这部手机的屏幕分辨率是多少呢？ 选择从第一题的信息入手。 第一题最后一问问你手机的品牌。 可以在 EXIF 中看到是 Xiaomi SM6115 (juice) 。后面是处理器的名称。搜索 SM6115 。可以发现是 骁龙 622。 然后搜索 小米骁龙 622 （其实上一步就可能搜到了）。只能搜到 Redmi Note 9 4G。 直接搜索此机型分辨率，得到答案 2340x1080。 航班 仔细观察，可以发现照片空中（白色云上方中间位置）有一架飞机。你能调查出这架

```python
from tqdm import tqdm
import requests
import base64

a = ["2610021", "2610020", "2610022", "2618733", "2610002", "2620033"] # 可能的邮政编码，其实已经确定是第一个了，不过多试试咯
b = ["2340x1080"]
flights = [ # 可能的航班，实际试的比较多，出于版面删去一部分
    ("HND", "UBJ", "7G15"),
    ("HND", "HKD", "JL589"),
    ("HND", "TKS", "NH285"),
    ("HND", "ITM", "JL131"),
    ("HND", "CTS", "ADO4731"),
    ("HND", "MSJ", "JL159"),
    ("HND", "OIT", "6J97"),
    ("HND", "FUK", "BC21"),
    ("HND", "MYJ", "NH595"),
    ("HND", "UBJ", "7G3815"),
    ("HND", "HKD", "NH557"),
    ("HND", "KMJ", "JL637"),
    ("HND", "IWK", "EH637"),
    ("HND", "OIT", "6J2497"),
    ("HND", "AKJ", "ADO87"),
    ("HND", "MMB", "ADO79"),
    ("HND", "UBJ", "JL295"),
    ("HND", "KLAX", "JL16"),
]

# https://flightaware.com/live/flight/ANA683/history/20220514/0915Z/RJTT/RJOA

flag = False
for x in a:
    if(flag): break
    for y in b:
        if(flag): break
        for i, j, k in tqdm(flights):
            ans = f"1={x}&2={y}&3={i}&4={j}&5={k}"
            name = base64.b64encode(ans.encode("utf-8")).decode()
            res = requests.get(f"http://{target_ip}:10055/{name}.txt")
            if res.status_code != 404:
                flag = True
                print("我超，找到了")
                print(x, y, i, j, k)
                break
if not flag:
    print("谔谔，没找到……")
```

**Expected:** https://flightaware.com/live/flight/ANA683/history/20221026/0915Z/RJTT/RJOA
...
https://flightaware.com/live/flight/ANA683/history/20220514/0915Z/RJTT/RJOA

### analysis: 无法 AC 的题目

通过阅读源码，发现静态数据和动态数据都存储在 data 目录下。 尝试读取后直接输出。成功。 但是动态数据由于设置了 0700 权限。 无法直接绕开。 尝试了自己 chmod 一下、通过 Python 间接读取等方法后未果。只做出来第一问。 ~~随便拼凑的代码有点烂（~~

```c
#include 
#include 
#include 

char data_in[1000], data_out[1000], N[1000];
char path_in[1000] = "./data/static.in";
char path_out[1000] = "./data/static.out";

void readFile(char filepath[], char res[]) {
    FILE *fp = fopen(filepath, "r");
    int idx = 0;
    while ((res[idx++] = fgetc(fp)) != EOF) {};
    for (; res[idx] != '\n'; idx--) res[idx] = '\0';
    res[idx] = '\0';
    fclose(fp);
}

int main() {
    readFile(path_in, data_in);
    scanf("%s", N);
    if (strcmp(N, data_in) == 0) {
        readFile(path_out, data_out);
        printf("%s\n", data_out);
        return 0;
    }
    // doesn't work
    for (int i = 0; i < 5; i++) {
        sprintf(path_in, "./data/dynamic%d.in", i);
        if (strcmp(N, data_in) == 0) {
            sprintf(path_out, "./data/dynamic%d.out", i);
            readFile(path_out, data_out);
            printf("%s\n", data_out);
            break;
        }
    }
    return 0;
}
```

### flag_recovery: flag1

直接写了一个读文件内容的程序。 没啥问题，甚至可以改下前面安全的在线评测的代码就可以直接复用。 第二问没试出来。

```c
#include 
#include 
int main() {
    char flag[128];
    FILE *fp = fopen("./flag1", "r");
    int idx = 0;
    while ((flag[idx++] = fgetc(fp))!= EOF) {}
    flag[idx-1] = '\0';
    printf("%s\n", flag);
    fclose(fp);
    return 0;
}
```

### analysis: 第一章-第一幕

根据提示寻找 BB84 的相关文章。发现其实很简单。 只要匹配 制备基地 和 测量基底 中相同的地方。把对应位中的量子态输出即可。 参照这个图（来源）： 于是根据这个可以简单写个代码； 由于限制了密钥长度至少为 10，所以需要简单构造一下：

```python
base = input()
quan = input()
check = input()

key = ''
for index, q in enumerate(quan):
    if(base[index] == check[index]):
        key+=q

print(key)
```

### analysis: 第一章-第一幕 (command 2)

根据提示寻找 BB84 的相关文章。发现其实很简单。 只要匹配 制备基地 和 测量基底 中相同的地方。把对应位中的量子态输出即可。 参照这个图（来源）： 于是根据这个可以简单写个代码； 由于限制了密钥长度至少为 10，所以需要简单构造一下：

Documented artifact:
+x+x+x+x+x+x+x+x+x+x+x+x+x
01010101010100101010010101
+++++x++++x+++x+++xx++x+x+
0001000100

0001000100

### analysis: 第二章-第一幕

一上来放一个大的电路图真吓坏我了。 我根据他提供的文档找了下相关资料。看了一个官方的视频。大概明白了其实这个电路图对于有线的位就是 1。 其他则是 0。 所以对着图打出来，根据题意按大端来，解下就好了（眼睛好疼）。

```python
one_bits = [
    0, 2, 3, 4, 5, 6, 8, 11, 12, 13, 17, 21, 22, 24, 26, 28, 29, 36, 37, 40, 42, 
    44, 45, 48, 49, 53, 54, 60, 61, 64, 65, 66, 68, 69, 72, 73, 77, 78, 80, 83,
    84, 85, 88, 89, 91, 92, 93, 94, 96, 97, 98, 101, 102, 104, 109, 110, 114, 115,
    117, 118, 121, 122, 125, 126
]

num = ['0' for _ in range(128)]
for one in one_bits:
    num[one] = '1'

res = ''.join(num)[::-1]

for i in range(0, 129-8, 8):
    ascii = int(res[i: i+8], 2)
    char = chr(ascii)
    print(char, end = '')
print('')
```

### analysis: 大力当然出奇迹啦~

根据提示直接暴力。 实现一个暴力函数。 注入到： 这个第一问也可以直接用的。 第二问需要跑一小会儿，就得到了答案：0010111110000110 。第三问应该是跑不出来的。 看了下题解，在理解范围之外。

```python
async def qwq(self):
     res = [bin(i)[2:].zfill(self.bitlength) for i in range(0, 2**self.bitlength)]
     for r in tqdm(res): # tqdm 统计进度
         self.inbits = [*map(int, list(r))]
        # 他这边有点类似于 vue 之类的前端框架做了数据绑定
        # 所以直接修改数据不会生效，需要触发一下。
         self.pc = len(self.branches)
         self.watch_pc(self.pc)
         if(bool(self.board)): 
             print(self.inbits, r)
             break
```

### analysis: 大力当然出奇迹啦~ (command 2)

根据提示直接暴力。 实现一个暴力函数。 注入到： 这个第一问也可以直接用的。 第二问需要跑一小会儿，就得到了答案：0010111110000110 。第三问应该是跑不出来的。 看了下题解，在理解范围之外。

```python
async def on_load(self, event: events.Load):
    pass # 省略前面
    qwq()
```

## Source

- Repository: `USTC-Hackergame/hackergame2022-writeups`
- Path: `players/zqm/README.md`
- Commit: `8dd02cd4a1e1208d9e6e2c2c84953ef85845af07`
- URL: https://github.com/USTC-Hackergame/hackergame2022-writeups/blob/8dd02cd4a1e1208d9e6e2c2c84953ef85845af07/players/zqm/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
