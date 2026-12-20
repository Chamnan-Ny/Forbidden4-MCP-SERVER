# Hackergame 2024 Writeup by lone

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8D379C923EB1CC64`
> Repository: USTC-Hackergame/hackergame2024-writeups
> Original path: players/lone/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/players/lone/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `ai_prompt_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

到中科大校 CTF 战队页 https://www.nebuu.la/ ，是终端风格 习惯性ls -lah，找到第二个flag(草)；help看看支持什么操作，env找到第一个flag

## Concept

到中科大校 CTF 战队页 https://www.nebuu.la/ ，是终端风格 习惯性ls -lah，找到第二个flag(草)；help看看支持什么操作，env找到第一个flag

## Objective

Reproduce the documented solution for Hackergame 2024 Writeup by lone and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 比大小王
- PaoluGPT
- PaoluGPT (command 2)

## Tools

python, file

## Phases

### analysis: 比大小王

删掉前端机器人方的计分代码，再写一段自动做题提交

Documented artifact:
let choice = '';
  if (state.value1  state.value2) {
    state.score1++;
    choice = '>';
  }
  state.value1 = state.values[state.score1][0];
  state.value2 = state.values[state.score1][1];
  state.inputs.push(choice);
  if (state.score1 === 100) {
    submit(state.inputs);
  }

### analysis: PaoluGPT

链接太多，先没想sql注入，看网页结构简单，先python脚本遍历找找，找到第一个flag 发现注入点，构造' or shown = false --,拿到第二个flag

```python
import re
import requests

# 从本地文件读取响应体内容
with open("./response_body.txt", "r") as file:
    response_body = file.read().decode('gbk', errors='replace')

# 解析响应体中的url链接
urls = re.findall(r'<a href="(.*?)"', response_body)

# 遍历链接内容并搜索目标字符串flag
for url in urls:
    try:
        # 获取链接的页面内容
        r = requests.get(url)
        page_content = r.content.decode('gbk', errors='replace')

        # 在页面内容中搜索目标字符串flag
        if "flag" in page_content:
            flag = re.search(r'<REDACTED_FLAG>', page_content).group()
            print(f"Found flag: {flag} in {url}")
    except Exception as e:
        print(f"Error accessing {url}: {e}")
```

### analysis: PaoluGPT (command 2)

链接太多，先没想sql注入，看网页结构简单，先python脚本遍历找找，找到第一个flag 发现注入点，构造' or shown = false --,拿到第二个flag

Documented artifact:
select id, title from messages where shown = true
select title, contents from messages where id = 'conversation_id'

## Source

- Repository: `USTC-Hackergame/hackergame2024-writeups`
- Path: `players/lone/README.md`
- Commit: `deb6fa3f906e2d0e905f5de5b12757d89f54f812`
- URL: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/players/lone/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
