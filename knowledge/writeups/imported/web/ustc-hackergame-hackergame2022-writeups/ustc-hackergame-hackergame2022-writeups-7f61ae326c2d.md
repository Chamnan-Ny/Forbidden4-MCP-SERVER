# LetianYuan

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3157AF366D7BB46E`
> Repository: USTC-Hackergame/hackergame2022-writeups
> Original path: players/LetianYuan/writeup.md
> Source: https://github.com/USTC-Hackergame/hackergame2022-writeups/blob/8dd02cd4a1e1208d9e6e2c2c84953ef85845af07/players/LetianYuan/writeup.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

1. 百度即可 2017-03 2. https://ftp.lug.ustc.edu.cn/%E6%B4%BB%E5%8A%A8/2022.9.20_%E8%BD%AF%E4%BB%B6%E8%87%AA%E7%94%B1%E6%97%A5/slides/gnome-wayland-user-perspective.pdf Kdenlive 3. 百度即可 12 4. github中搜索即可https://github.com/torvalds/linux/commit/dcd46d897adb70d63e025f175a00a89797d31a43 dcd46d897adb70d63e025f175a00a89797d31a43 5. 爆破域名，实在想不到什么好的办法，md5值的信息我认为相当于没有 以下是生成爆破词典的代码 import java.io.*; import java.nio.file.Files; import java.nio.file.Paths; class Main { public static String[] domains = {"com", "net", "edu", "org"}; public static PrintWriter pw; public static final int MAX_LEN = 6; public static String ans; public static boolean[] vis; public static int charUsed = 0; public static int ord(char

## Concept

1. 百度即可 2017-03 2. https://ftp.lug.ustc.edu.cn/%E6%B4%BB%E5%8A%A8/2022.9.20_%E8%BD%AF%E4%BB%B6%E8%87%AA%E7%94%B1%E6%97%A5/slides/gnome-wayland-user-perspective.pdf Kdenlive 3. 百度即可 12 4. github中搜索即可https://github.com/torvalds/linux/commit/dcd46d897adb70d63e025f175a00a89797d31a43 dcd46d897adb70d63e025f175a00a89797d31a43 5. 爆破域名，实在想不到什么好的办法，md5值的信息我认为相当于没有 以下是生成爆破词典的代码 import java.io.*; import java.nio.file.Files; import java.nio.file.Paths; class Main { public static String[] domains = {"com", "net", "edu", "org"}; public static PrintWriter pw; public static final int MAX_LEN = 6; public static String ans; public static boolean[] vis; public static int charUsed = 0; public static int ord(char

## Objective

Reproduce the documented solution for LetianYuan and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 喵咪问答喵
- 家目录里的秘密
- HeiLang
- HeiLang (command 2)

## Tools

python, pwntools, file, x64dbg, pycryptodome

## Phases

### analysis: 喵咪问答喵

1. 百度即可 2017-03 2. https://ftp.lug.ustc.edu.cn/%E6%B4%BB%E5%8A%A8/2022.9.20_%E8%BD%AF%E4%BB%B6%E8%87%AA%E7%94%B1%E6%97%A5/slides/gnome-wayland-user-perspective.pdf Kdenlive 3. 百度即可 12 4. github中搜索即可https://github.com/torvalds/linux/commit/dcd46d897adb70d63e025f175a00a89797d31a43 dcd46d897adb70d63e025f175a00a89797d31a43 5. 爆破域名，实在想不到什么好的办法，md5值的信息我认为相当于没有 以下是生成爆破词典的代码 import java.io.*; import java.nio.file.Files; import java.nio.file.Paths; class Main { public static String[] domains = {"com", "n

Documented artifact:
flag1：<REDACTED_FLAG>
flag2：<REDACTED_FLAG>

**Expected:** return vis[idx]; } public static void dfs(int len, String domain) { if (len == 0) { if (charUsed == 6) pw.

### analysis: 家目录里的秘密

直接使用windows的搜索功能即可找到第一个flag 然后很容易在user\.config\rclone\rclone.conf中找到加密后的第二个flag 使用这篇文章的代码对其进行解密即可https://forum.rclone.org/t/how-to-retrieve-a-crypt-password-from-a-config-file/20051

Documented artifact:
<REDACTED_FLAG>
<REDACTED_FLAG>

**Expected:** tqqTq4tmQRDZ0sT_leJr7-WtCiHVXSMrVN49dWELPH1uce-5DPiuDtjBUN3EI38zvewgN5JaZqAirNnLlsQ

### analysis: HeiLang

先将源文件转译，转译脚本如下 然后直接运行即可

```java
import java.io.*;
import java.nio.file.Files;
import java.nio.file.Paths;
import java.util.Scanner;

class Main {
    public static PrintWriter pw;
    public static Scanner scn;

    public static void main(String[] args) throws IOException {
        pw = new PrintWriter(Files.newOutputStream(Paths.get("tmp.py")));
        scn = new Scanner(Files.newInputStream(Paths.get("getflag.hei.py")));
        while (scn.hasNextLine()) {
            String line = scn.nextLine();
            if (line.matches("a\\[.*] = \\d*")) {
                line = line.replaceAll("a\\[", "");
                line = line.replaceAll("] =", " |");
                String[] wds = line.split("\\|");
                String tgt = wds[wds.length - 1];
                for (int i = 0; i < wds.length - 1; i++) {
                    pw.println("a[" + wds[i].trim() + "] = " + tgt.trim());
                }
            } else {
                pw.println(line);
            }
        }
        pw.flush();
    }
}
```

### analysis: HeiLang (command 2)

先将源文件转译，转译脚本如下 然后直接运行即可

```bash
python getflag.hei.py
```

### analysis: HeiLang (command 3)

先将源文件转译，转译脚本如下 然后直接运行即可

Documented artifact:
<REDACTED_FLAG>

### analysis: Xcaptcha

首先burpsuite抓包得到cookie，然后直接使用python脚本答题即可

```python
import re
import requests

from requests.cookies import RequestsCookieJar

def delegateExit(info: str) -> None:
    print(info)
    exit(0)

def tryGet() -> tuple[str, RequestsCookieJar]:
    url = "http://{target_ip}:10047/xcaptcha"
    headers = {
        "Cookie": "session="
    }
    response = requests.get(url, headers=headers)
    content = response.content
    if b"Error" in content:
        delegateExit("[!] Token Error.")
    elif re.search("\\d+\\+\\d+", str(content)) is None:
        delegateExit("[!] Failed To Get.")
    print("[+] Connected.")
    return str(content), response.cookies

def solveQuestions(content: str) -> tuple[int]:
    questions = re.findall("\\d+\\+\\d+", str(content))
    print("[+] Found Questions:")
    print(questions[0])
    print(questions[1])
    print(questions[2])
    return eval(questions[0]), eval(questions[1]), eval(questions[2])

def tryPost(q1: int, q2: int, q3: int, cookies: RequestsCookieJar) -> None:
    url = "http://{target_ip}:10047/xcaptcha"
    answer = {"captcha1": q1, "captcha2": q2, "captcha3": q3}
    response = requests.post(url, cookies=cookies, data=answer)
    content = str(response.content)
    if "flag" in content:
        print("[+] Success. Flag is " + str(re.findall("flag\\{.*}", content)[0]))

if __name__ == "__main__":
    content, cookies = tryGet()
    q1, q2, q3 = solveQuestions(content)
    tryPost(q1, q2, q3, cookies)
```

**Expected:** [+] Connected.
[+] Found Questions:
140632393522811831662390713481098265818+146457206064950917685876190930271594930
272222674865958164671013710276520412585+310865132057337217153889327449487765910
21303904177938098230739662524440294816+74374560207766851953394017571113289108
[+] Success. Flag is <REDACTED_FLAG>

### analysis: 旅行照片 2.0

exif信息如下 那么答案显而易见 拍照人手机的型号可以通过EXIF信息轻松推断，手机型号为小米，芯片型号是高通SM6115，即骁龙662。百度搜到这款手机为红米Note 9，进而继续搜索屏幕分辨率，得到结果为2340x1080 首先使用bigjpg对照片去噪，https://bigjpg.com/zh。可以明显地发现照片上有“WELCOME TO ZOZOMA\*\*\*E STADIUM”的文字，文字右边有“顶点”和几个日文，经过谷歌搜索，基本可以确定是日本的zozo marine stadium，即日本千叶市棒球场 所以拍照人所在地点为其正东方的APA HOTEL，其邮编可以在谷歌地图上直接查询到，为2610021 图中飞机明显飞行位置较低，不是刚刚起飞就是快要降落，EXIF信息中已经告知了照片拍摄时间为2022:05:14 18:23:35.220027+09:00，所以航班的起飞或降落时间可以大致推断 图中飞机是机头向右的，结合拍摄视角，可以推断是往北飞行的 在谷歌地图上搜索，拍照人所在地点附近只有东京国际机场，并且东京国际机场位于拍照人的西南方，所以基本上可以确定飞机是刚刚

Documented artifact:

   
      
         
             ......
         
         HDR+ 1.0.345618096zdy
         2022-05-14T18:23:35.220027+09:00
         2022-05-14T18:23:35
         2022-05-14T18:23:35.220027+09:00
         200000/1000
         2022-05-14T18:23:35.983667904+

**Expected:** MT0yNjEwMDIxJjI9MjM0MHgxMDgwJjM9SE5EJjQ9SElKJjU9Tkg2ODM%3d.txt

### analysis: 旅行照片 2.0 (command 2)

exif信息如下 那么答案显而易见 拍照人手机的型号可以通过EXIF信息轻松推断，手机型号为小米，芯片型号是高通SM6115，即骁龙662。百度搜到这款手机为红米Note 9，进而继续搜索屏幕分辨率，得到结果为2340x1080 首先使用bigjpg对照片去噪，https://bigjpg.com/zh。可以明显地发现照片上有“WELCOME TO ZOZOMA\*\*\*E STADIUM”的文字，文字右边有“顶点”和几个日文，经过谷歌搜索，基本可以确定是日本的zozo marine stadium，即日本千叶市棒球场 所以拍照人所在地点为其正东方的APA HOTEL，其邮编可以在谷歌地图上直接查询到，为2610021 图中飞机明显飞行位置较低，不是刚刚起飞就是快要降落，EXIF信息中已经告知了照片拍摄时间为2022:05:14 18:23:35.220027+09:00，所以航班的起飞或降落时间可以大致推断 图中飞机是机头向右的，结合拍摄视角，可以推断是往北飞行的 在谷歌地图上搜索，拍照人所在地点附近只有东京国际机场，并且东京国际机场位于拍照人的西南方，所以基本上可以确定飞机是刚刚

```python
import base64

flights = {"7G": (1, 100), "JL": (1, 1000), "NH": (1, 4000)}
airports = ['MSJ', 'HIJ', 'WKJ', 'MBE', 'FUK', 'KMQ', 'KMJ', 'MYJ', 'GAJ', 'PEK', 'SGN', 'AOJ', 'OIT', 'HND', 'CAN',
            'MMB', 'MMY', 'AXJ', 'KOJ', 'UKB', 'MNL', 'HNL', 'SIN', 'IST', 'OKA', 'OBO', 'IWJ', 'LHR', 'KUH', 'SYO',
            'TEB', 'UBJ', 'HSG', 'NGS', 'KKJ', 'LAX', 'TOY', 'TTJ', 'AXT', 'HEL', 'SDM', 'OKJ', 'JFK', 'ATL', 'KMI',
            'TAK', 'HAN', 'SHI', 'SYD', 'CGK', 'TSA', 'FRA', 'SFO', 'HKD', 'PVG', 'KUL', 'IZO', 'GMP', 'ITM', 'MUC',
            'HKG', 'ISG', 'NGO', 'XSP', 'YGJ', 'SEA', 'NTQ', 'ONJ', 'IWK', 'ORD', 'KCZ', 'DEL', 'CTS', 'HAC', 'AKJ',
            'TKS', 'DFW', 'ASJ', 'SHM', 'SHB', 'BKK', 'KIX', 'TPE', 'CDG']

a1 = "2610021"
a2 = "2340x1080"
a3 = "HND"
with open("tmp.dict", "w") as f:
    for a4 in airports:
        for key in flights:
            for number in range(flights[key][0], flights[key][1]):
                a5 = key + str(number)
                answer = base64.b64encode(f"1={a1}&2={a2}&3={a3}&4={a4}&5={a5}".encode("ascii"))
                f.write(str(answer)[2:-1])
                f.write("\n")
```

**Expected:** MT0yNjEwMDIxJjI9MjM0MHgxMDgwJjM9SE5EJjQ9SElKJjU9Tkg2ODM%3d.txt

### analysis: 旅行照片 2.0 (command 3)

exif信息如下 那么答案显而易见 拍照人手机的型号可以通过EXIF信息轻松推断，手机型号为小米，芯片型号是高通SM6115，即骁龙662。百度搜到这款手机为红米Note 9，进而继续搜索屏幕分辨率，得到结果为2340x1080 首先使用bigjpg对照片去噪，https://bigjpg.com/zh。可以明显地发现照片上有“WELCOME TO ZOZOMA\*\*\*E STADIUM”的文字，文字右边有“顶点”和几个日文，经过谷歌搜索，基本可以确定是日本的zozo marine stadium，即日本千叶市棒球场 所以拍照人所在地点为其正东方的APA HOTEL，其邮编可以在谷歌地图上直接查询到，为2610021 图中飞机明显飞行位置较低，不是刚刚起飞就是快要降落，EXIF信息中已经告知了照片拍摄时间为2022:05:14 18:23:35.220027+09:00，所以航班的起飞或降落时间可以大致推断 图中飞机是机头向右的，结合拍摄视角，可以推断是往北飞行的 在谷歌地图上搜索，拍照人所在地点附近只有东京国际机场，并且东京国际机场位于拍照人的西南方，所以基本上可以确定飞机是刚刚

Documented artifact:
1=2610021&2=2340x1080&3=HND&4=HIJ&5=NH683

**Expected:** MT0yNjEwMDIxJjI9MjM0MHgxMDgwJjM9SE5EJjQ9SElKJjU9Tkg2ODM%3d.txt

### analysis: LaTeX机器人（比官方题解优）

输入\<REDACTED_FLAG>即可得到第一个flag 输入以下内容即可得到第二个flag

Documented artifact:
\catcode`\#=\active \def#{\#} \catcode`\_=\active \def_{\_} {\input{"/flag2"}}

### analysis: LaTeX机器人（比官方题解优） (command 2)

输入\<REDACTED_FLAG>即可得到第一个flag 输入以下内容即可得到第二个flag

Documented artifact:
<REDACTED_FLAG>
<REDACTED_FLAG>

### flag_recovery: flag1

编译上传运行可以直接得到

```c
#include 

char buf[1024];
int main(void)
{
    printf("Hello, world!\n");
    FILE *file = fopen("/flag1", "r");
    fgets(buf, 1024, file);
    puts(buf);
    return 0;
}
```

## Source

- Repository: `USTC-Hackergame/hackergame2022-writeups`
- Path: `players/LetianYuan/writeup.md`
- Commit: `8dd02cd4a1e1208d9e6e2c2c84953ef85845af07`
- URL: https://github.com/USTC-Hackergame/hackergame2022-writeups/blob/8dd02cd4a1e1208d9e6e2c2c84953ef85845af07/players/LetianYuan/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
