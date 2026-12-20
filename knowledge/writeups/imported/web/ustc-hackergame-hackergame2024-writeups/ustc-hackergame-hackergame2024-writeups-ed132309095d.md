# MoeMagicMango (KoiMeautily) Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BE06EE9DBD96F536`
> Repository: USTC-Hackergame/hackergame2024-writeups
> Original path: players/KoiMeautily/readme.md
> Source: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/players/KoiMeautily/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

根据题目，先找一下 中国科学技术大学校内 CTF 战队的招新主页 在哪 查询了一下是 https://www.nebuu.la/ 使用 ls -all 就找到了第二个 .flag, cat一下就可以得到了 使用env 就可以得到第一个 flag 小提示： 如果使用 sudo -i ，你会被传到某个番剧页面（（（

## Concept

根据题目，先找一下 中国科学技术大学校内 CTF 战队的招新主页 在哪 查询了一下是 https://www.nebuu.la/ 使用 ls -all 就找到了第二个 .flag, cat一下就可以得到了 使用env 就可以得到第一个 flag 小提示： 如果使用 sudo -i ，你会被传到某个番剧页面（（（

## Objective

Reproduce the documented solution for MoeMagicMango (KoiMeautily) Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 签到 again
- 猫咪问答（Hackergame 十周年纪念版）
- 比大小王
- 比大小王 (command 2)

## Tools

file

## Phases

### analysis: 签到 again

根据题目，先找一下 中国科学技术大学校内 CTF 战队的招新主页 在哪 查询了一下是 https://www.nebuu.la/ 使用 ls -all 就找到了第二个 .flag, cat一下就可以得到了 使用env 就可以得到第一个 flag 小提示： 如果使用 sudo -i ，你会被传到某个番剧页面（（（

Documented artifact:
<REDACTED_FLAG>
<REDACTED_FLAG>

### analysis: 猫咪问答（Hackergame 十周年纪念版）

1. 采取关键词 Hackergame 2015 ，前一天晚上，赛前讲座 扒一下 大概可以得到这个页面 https://lug.ustc.edu.cn/wiki/sec/contest.html 2. 在 https://lug.ustc.edu.cn/wiki/lug/events/hackergame/ 上面查看活动记录 可以查询到是 2682 人 （2019年 hg） 3. Hackergame 2018 热门检索词成为了科大图书馆当月热搜第一 这个思路其实是去hg 2018 的 writeup 扒了 https://github.com/ustclug/hackergame2018-writeups/blob/master/misc/others.md 在这边就有写到了（ 4. 关键词 USENIX Security , 学术会议 , 中国科学技术大学(USTC), 电子邮件伪造攻击 https://www.usenix.org/conference/usenixsecurity24/ 扒一下conference 然后发现了这篇 https://www.usenix.org/c

Documented artifact:
<REDACTED_FLAG>
<REDACTED_FLAG>

### analysis: 比大小王

什么小猿口算 for Hackergame 2024 我的方法比较简单： 根据提交得知他传的是一个 inputs 的数组，里面是 > < 这两个字符的列表 每次打开，都会向 http://{target_ip}:12122/game 请求题目 写了个py脚本 ，然后在10s内用在 console submit([input]) 即可 为什么呢，因为我发现好像直接用py会说数据异常，不给flag（

Documented artifact:
fetch('/submit', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({inputs}),
      })

### analysis: 比大小王 (command 2)

什么小猿口算 for Hackergame 2024 我的方法比较简单： 根据提交得知他传的是一个 inputs 的数组，里面是 >  data[1]:
        answers.append('>')
    elif data[0] < data[1]:
        answers.append('<')
    else:
        print("Throw new err?")
        
print(answers)

### analysis: PaoluGPT

我也不知道我怎么干的，但是确实得到了（ 1' or contents like '%flag%' 本来是注入这个的，但是他好像会因为某些原因把第二个也漏出来？ 思索，然后发现我自己以前写过的代码也能这么注入（害怕

Documented artifact:
<REDACTED_FLAG>
<REDACTED_FLAG>

### analysis: 不宽的宽字符

UTF 16 LE -> UTF 8 以UTF8的方式读取 UTF16LE 获取 Z:/TheFlag 最终是这个 => 㩚瑜敨汦条 但是我们需要让他结束，所以说需要加个/0这样子的来停止 思考了一下 打了个空格，然后过了

Documented artifact:
<REDACTED_FLAG>

### analysis: Node.js is Web Scale

嗯哼 ？ 然后让他直接去读flag即可

Documented artifact:
// GET /api/store - Retrieve the current KV store
app.get("/api/store", (req, res) => {
  res.json(store);
});

// POST /set - Set a key-value pair in the store
app.post("/set", (req, res) => {
  const { key, value } = req.body;

  const keys = key.split(".");
  let current = store;

  for (let i = 0; i < keys.length - 1; i++) {
    const key = keys[i];
    if (!current[key]) {
      current[key] = {};
    }
    current = current[key];
  }

  // Set the value at the last key
  current[keys[keys.length - 1]] = value;

  res.json({ message: "OK" });
});

**Expected:** __proto__.cmd cat /flag

### analysis: 无法获得的秘密

一开始我是想着，直接 base64 secret > file.txt 区区 512 kb，洒洒水啦（ 之后想了下，能不能通过qrss来实现极限压缩，先传进去 https://github.com/qifi-dev/qrs 之后给他干到了 打包70kb 单文件，传了进去，然后用了四五次差不多弄好的 传的方法使用Pyautogui,代码如下

```text
import time
import pyautogui

with open('hash.txt', 'r', encoding='utf-8') as file:
    content = file.read()

time.sleep(10)
pyautogui.typewrite(content, interval=0.0001)
```

### analysis: 先不说关于我从零开始独自 balbalabala什么

然后看了下他是个比较的玩意，~~什么wordle加强版 英专生狂喜~~ 原文就是这个

**Expected:** In the grand hall of Hackergame 2024, where the walls are lined with screens showing the latest exploits from the cyber world, contestants gathered in a frenzy, their eyes glued to the virtual exploits. The atmosphere was electric, with the smell of freshly brewed coffee mingling with the scent of burnt Ethernet cables. As the first challenge was announced, a team of hackers, dressed in lab coats and carrying laptops, sprinted to the nearest server room, their faces a mix of excitement and determination. The game was on, and the stakes were high, with the ultimate prize being a golden trophy and the bragging rights to say they were the best at cracking codes and hacking systems in the land of the rising sun.

## Source

- Repository: `USTC-Hackergame/hackergame2024-writeups`
- Path: `players/KoiMeautily/readme.md`
- Commit: `deb6fa3f906e2d0e905f5de5b12757d89f54f812`
- URL: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/players/KoiMeautily/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
