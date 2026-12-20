# Palve

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0261AC213AF102DA`
> Repository: USTC-Hackergame/hackergame2024-writeups
> Original path: players/Palve/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/players/Palve/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

今年的 Hackergame 鸽了，撞上了强网，~~被打的找不到北~~。按照惯例，今年也简单的做一下吧 最终名次 392/2460 ，以下 wp 包含了已做出和部分有思路但没时间继续做的题，最后一次 flag 提交时间为 2024-11-03 18:50:45 ，排名 142 本来想着~~裤裆里还藏了6个flag~~，在结束之前交上狠狠上一波分，结果睡过了头🤡 凭个人的一己之力，成功为 hg2024 贡献了两个花絮 历年官方题解： ​ 2023 ​ 2022 ​ 2021 ​ 2020 ​ 2019 ​ 2018

## Concept

今年的 Hackergame 鸽了，撞上了强网，~~被打的找不到北~~。按照惯例，今年也简单的做一下吧 最终名次 392/2460 ，以下 wp 包含了已做出和部分有思路但没时间继续做的题，最后一次 flag 提交时间为 2024-11-03 18:50:45 ，排名 142 本来想着~~裤裆里还藏了6个flag~~，在结束之前交上狠狠上一波分，结果睡过了头🤡 凭个人的一己之力，成功为 hg2024 贡献了两个花絮 历年官方题解： ​ 2023 ​ 2022 ​ 2021 ​ 2020 ​ 2019 ​ 2018

## Objective

Reproduce the documented solution for Palve and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 签到
- 喜欢做签到的 CTFer 你们好呀
- 5.10 月 18 日 Greg Kroah-Hartman 向 Linux 邮件列表提交的一个 patch 把大量开发者从 MAINTAINERS 文件中移除。这个 patch 被合并进 Linux mainline 的 commit id 是多少？
- 比大小王

## Tools

sqlmap, python, docker

## Phases

### analysis: 签到

签到当然是签到，参考历年的做法，先疯狂点击等不及了，马上启动!然后改 false 为 true 就可得 flag

Documented artifact:
/?pass=true

### analysis: 喜欢做签到的 CTFer 你们好呀

快来一起 sudo 看奶龙，据说看完奶龙会得到flag ~~我才是奶龙（大雾~~ 当时先做出来的是 Checkin Again & Again ，简单粗暴的 ls -alh 就看到了flag。Checkin Again 其实是实在找不到在哪，遂看起了网页源代码，瞎拖看到了 NixOS ，狂拍脑袋就得到了第一问的 flag。

```bash
env
cat .flag
```

### analysis: 5.10 月 18 日 Greg Kroah-Hartman 向 Linux 邮件列表提交的一个 patch 把大量开发者从 MAINTAINERS 文件中移除。这个 patch 被合并进 Linux mainline 的 commit id 是多少？

6e90b6 见https://lore.kernel.org/all/769032f6-2f20-406c-99df-92acd2c1269a@metux.net/

**Expected:** This is following the logic of commit
6e90b675cf942e50c70e8394dfb5862975c3b3b2.

### analysis: 比大小王

~~我可是比大小高手~~ 通过对题目请求的抓包可以发现，每次选择后会有 200 毫秒不能操作，可以尝试劫持响应包来解这一限制。但是当修改完响应包再次提交答案之后，后端会返回检测到异常提交 并且不返回任何报错（挠头。 修改了后端返回的题目之后还是过不了 (大怒 最终从 js 入手，在修改了选择的限制之后，在控制台执行了以下 js 代码后得到 flag

```javascript
function f() {
  if (state.score1 ');
    }
    setTimeout(f, 1);
  }
}

f();

function chooseAnswer(choice) {
  if (!state.allowInput) {
    return;
  }
  state.inputs.push(choice);
  let correct;
  if (state.value1  state.value2 && choice === '>') {
    correct = true;
    state.score1++;
    document.getElementById('answer').style.backgroundColor = '#5e5';
  } else {
    correct = false;
    document.getElementById('answer').style.backgroundColor = '#e55';
  }
  document.getElementById('answer').textContent = choice;
  document.getElementById('score1').textContent = state.score1;
  document.getElementById('progress1').style.width = `${state.score1}%`;
  state.allowInput = false;
  setTimeout(() => {
    if (state.score1 === 100) {
      submit(state.inputs);
    } else if (correct) {
      state.value1 = state.values[state.score1][0];
      state.value2 = state.values[state.score1][1];
      state.allowInput = true;
      document.getElementById('value1').textContent = state.value1;
      document.getElementById('value2').textContent = state.value2;
      document.getElementById('answer').textContent = '?';
      document.getElementById('answer').style.backgroundColor = '#fff';
    } else {
      state.allowInput = false;
      state.stopUpdate = true;
      document.getElementById('dialog').textContent = '你选错了，挑战失败！';
      document.getElementById('dialog').style.display = 'flex';
    }
  }, 1);  // 200 改成 1
}
```

### analysis: 千里挑一

~~众所周知，~~这么多 chat history 里找那个 flag 不现实，那就简单粗暴的给所有页面爬下来搜flag 为什么不是114154行 （😡

```python
import requests
from bs4 import BeautifulSoup

base_url = "https://chal01-b3z64rsh.hack-challenge.lug.ustc.edu.cn:8443"

headers = {
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
    "Accept-Encoding": "gzip, deflate, br, zstd",
    "Accept-Language": "zh-CN,zh;q=0.9",
    "Cache-Control": "no-cache",
    "Connection": "keep-alive",
    "Cookie": "changeme",
    "Host": "chal01-b3z64rsh.hack-challenge.lug.ustc.edu.cn:8443",
    "Pragma": "no-cache",
    "Referer": "https://chal01-b3z64rsh.hack-challenge.lug.ustc.edu.cn:8443/list",
    "Sec-Fetch-Dest": "document",
    "Sec-Fetch-Mode": "navigate",
    "Sec-Fetch-Site": "same-origin",
    "Sec-Fetch-User": "?1",
    "Upgrade-Insecure-Requests": "1",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/{target_ip} Safari/537.36",
    "sec-ch-ua": '"Chromium";v="130", "Google Chrome";v="130", "Not?A_Brand";v="99"',
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": '"Windows"'
}

response = requests.get(base_url + "/list", headers=headers)
if response.status_code != 200:
    print(f"访问失败状态码: {response.status_code}")
    exit()

soup = BeautifulSoup(response.text, "html.parser")

view_links = []
for link in soup.find_all("a"):
    href = link.get("href")
    if href and "view?conversation_id=" in href:
        view_links.append(href)

with open("output.txt", "w", encoding="utf-8") as output_file:
    for link in view_links:
        response = requests.get(base_url + link, headers=headers)
        if response.status_code == 200:
            soup = BeautifulSoup(response.text, "html.parser")
            content = soup.get_text(separator="\n").strip()
            output_file.write(content + "\n\n")
            print(f"成功访问: {link}")
        else:
            print(f"访问失败: {link}，状态码: {response.status_code}")

print("saved to output.txt")
```

### analysis: 窥视未知

当时挠破脑袋都没想到未知到底未知到哪了，看完附件之后恍然~~大雾~~ （确诊为未为注意力不集中导致的 attention is all you need! sqlmap --cookie dump 一把嗦 拖出来之后搜flag即可得到藏着的flag 对应的文章的uuid应该是24052425-8f7e-4e97-bdc5-b10f13d9538d 请详细解释以下名词： 水产养殖业中的现状

```bash
sqlmap -u "https://chal01-yh8m6qof.hack-challenge.lug.ustc.edu.cn:8443/view?conversation_id=3e82ebb0-cc9e-4f12-b76c-d35c0d979bf5" --cookie "changeme" --dbms=sqlite --dump | grep 'flag'
```

### flag_recovery: 强大的正则表达式（藏裤裆的flag

第一问 阅读源码后知道需要实现16的取模，能否被16整除只需要看后4位，只需要~~暴力匹配~~后四位即可得到 flag ，见以下借助GPT得到的逆天表达式

**Expected:** (0|1|2|3|4|5|6|7|8|9)*((0|2|4|6|8)(000|016|032|048|064|080|096|112|128|144|160|176|192|208|224|240|256|272|288|304|320|336|352|368|384|400|416|432|448|464|480|496|512|528|544|560|576|592|608|624|640|656|672|688|704|720|736|752|768|784|800|816|832|848|864|880|896|912|928|944|960|976|992)|(1|3|5|7|9)(008|024|040|056|072|088|104|120|136|152|168|184|200|216|232|248|264|280|296|312|328|344|360|376|392|408|424|440|456|472|488|504|520|536|552|568|584|600|616|632|648|664|680|696|712|728|744|760|776|792|808|824|840|856|872|888|904|920|936|952|968|984|1000))

### analysis: 题目A

最简单了，填空题 !/usr/bin/python3 import atexit, base64, flask, itertools, os, re def crc(input: bytes) -> int: poly, poly_degree = 'AaaaaaAaaaAAaaaaAAAAaaaAAAaAaAAAAaAAAaaAaaAaaAaaA', 48 assert len(poly) == poly_degree + 1 and poly[0] == poly[poly_degree] == 'A' flip = sum(['a', 'A'].index(poly[i + 1]) > 1) ^ (flip if digest & 1 == 1 else 0) return digest ^ (1  bytes: digest = crc(input) u2, u1, u0 = 0xCb4EcdfD0A9F, 0xa9dec1C1b7A3, 0x60c4B0aAB4Bf assert (u2

Documented artifact:
### 优雅的不等式（藏裤裆的flag

#### Easy

偷懒问 AI 直接得到表达式 `4*((1-x**2)**(1/2)-(1-x**2))`

### 无法获得的秘密 （藏裤裆的flag

之前在网上冲浪看到过一个用二维码来传输数据的帖子，恰好可以用在这道题上

在 Github 上搜 repo `qrtransfer`

然后手机对着扫码就能得到秘密

### ZFS （藏裤裆的flag、花絮

作为 zfs ~~资深玩家~~，那么恢复几个文件肯定是绰绰有余，先给对应的镜像拖下来挂载到 mirrors上（敲重点，~~后边要考~~）。拿到对应的 pool 之后先查看对应的快照 `zfs list -t snapshot` ，恢复其中的快照之后还是没看到对应的文件（挠头

既然是 zfs ，肯定可以 `zfs send` ，默认情况下是明文发送的，那么手搓一个stream 文件直接 grep 就能得到flag

第二问我用 `testdisk` 恢复出来一个 shell script (f0008452.sh)，不会做，放弃 （我怎么没用想到用zdb啊 悲）

**Expected:** 在做完这道题之后，**下意识**的执行了以下命令，进一步导致mirrors体面
...
其实执行之后发现有一段时间的卡顿，遂立即 `CTRL+C` 停止，幸运的是，hg2024 被成功 unmount 了，不幸的是，ubuntu 这个 repo 也被 unmount 掉了，其他 repo 暂时不受影响。至此，当事人并未发现任何异常，也没有检查原有的 dataset 的挂载状态便登出了服务器，直到...... 邮件一记[重锤](https://github.com/NYIST-CIPS/issues/issues/11)狠狠敲在当事人脑门。

见以下聊天记录	**hg 如何让几百公里外的镜像站体面**
...
本地导出后上传到环境中， 使用 `sudo docker image load` 导入，执行以下命令即可得到 flag
...
### 零知识数独

只会个第一问，简单粗暴的修改响应包然后就能拿到 香香软软的 flag

### analysis: 题目A (command 2)

最简单了，填空题 !/usr/bin/python3 import atexit, base64, flask, itertools, os, re def crc(input: bytes) -> int: poly, poly_degree = 'AaaaaaAaaaAAaaaaAAAAaaaAAAaAaAAAAaAAAaaAaaAaaAaaA', 48 assert len(poly) == poly_degree + 1 and poly[0] == poly[poly_degree] == 'A' flip = sum(['a', 'A'].index(poly[i + 1]) > 1) ^ (flip if digest & 1 == 1 else 0) return digest ^ (1  bytes: digest = crc(input) u2, u1, u0 = 0xCb4EcdfD0A9F, 0xa9dec1C1b7A3, 0x60c4B0aAB4Bf assert (u2

Documented artifact:
### Docker for Everyone Plus  （藏裤裆的flag

第一问简单，Windows 用户只需要一个 xshell 即可解决使用 ZMODEM 传输文件的问题

其实最主要的还是要进到 /tmp 或 tmpfs下，不然会传不上去

先在本地手动构建一个镜像

**Expected:** 在做完这道题之后，**下意识**的执行了以下命令，进一步导致mirrors体面
...
其实执行之后发现有一段时间的卡顿，遂立即 `CTRL+C` 停止，幸运的是，hg2024 被成功 unmount 了，不幸的是，ubuntu 这个 repo 也被 unmount 掉了，其他 repo 暂时不受影响。至此，当事人并未发现任何异常，也没有检查原有的 dataset 的挂载状态便登出了服务器，直到...... 邮件一记[重锤](https://github.com/NYIST-CIPS/issues/issues/11)狠狠敲在当事人脑门。

见以下聊天记录	**hg 如何让几百公里外的镜像站体面**
...
本地导出后上传到环境中， 使用 `sudo docker image load` 导入，执行以下命令即可得到 flag
...
### 零知识数独

只会个第一问，简单粗暴的修改响应包然后就能拿到 香香软软的 flag

### analysis: 题目A (command 3)

最简单了，填空题 !/usr/bin/python3 import atexit, base64, flask, itertools, os, re def crc(input: bytes) -> int: poly, poly_degree = 'AaaaaaAaaaAAaaaaAAAAaaaAAAaAaAAAAaAAAaaAaaAaaAaaA', 48 assert len(poly) == poly_degree + 1 and poly[0] == poly[poly_degree] == 'A' flip = sum(['a', 'A'].index(poly[i + 1]) > 1) ^ (flip if digest & 1 == 1 else 0) return digest ^ (1  bytes: digest = crc(input) u2, u1, u0 = 0xCb4EcdfD0A9F, 0xa9dec1C1b7A3, 0x60c4B0aAB4Bf assert (u2

**Expected:** 在做完这道题之后，**下意识**的执行了以下命令，进一步导致mirrors体面
...
其实执行之后发现有一段时间的卡顿，遂立即 `CTRL+C` 停止，幸运的是，hg2024 被成功 unmount 了，不幸的是，ubuntu 这个 repo 也被 unmount 掉了，其他 repo 暂时不受影响。至此，当事人并未发现任何异常，也没有检查原有的 dataset 的挂载状态便登出了服务器，直到...... 邮件一记[重锤](https://github.com/NYIST-CIPS/issues/issues/11)狠狠敲在当事人脑门。

见以下聊天记录	**hg 如何让几百公里外的镜像站体面**
...
本地导出后上传到环境中， 使用 `sudo docker image load` 导入，执行以下命令即可得到 flag
...
### 零知识数独

只会个第一问，简单粗暴的修改响应包然后就能拿到 香香软软的 flag

## Source

- Repository: `USTC-Hackergame/hackergame2024-writeups`
- Path: `players/Palve/README.md`
- Commit: `deb6fa3f906e2d0e905f5de5b12757d89f54f812`
- URL: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/players/Palve/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
