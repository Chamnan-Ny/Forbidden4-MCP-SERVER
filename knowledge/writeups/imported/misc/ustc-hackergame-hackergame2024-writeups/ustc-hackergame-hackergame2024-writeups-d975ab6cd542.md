# crack

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-54966C094D849454`
> Repository: USTC-Hackergame/hackergame2024-writeups
> Original path: players/inuEbisu/catquiz/crack.py
> Source: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/players/inuEbisu/catquiz/crack.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

for i in range(1, 10000): print(i) ans["q4"] = i res = requests.post(url, data = ans, headers = headers) score = int(re.findall(score_pattern, res.text)[0]) if not score == 85: break

## Concept

for i in range(1, 10000): print(i) ans["q4"] = i res = requests.post(url, data = ans, headers = headers) score = int(re.findall(score_pattern, res.text)[0]) if not score == 85: break

## Objective

Use the documented crack script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- crack
- miscellaneous

## Phases

### analysis: Review the documented script

for i in range(1, 10000): print(i) ans["q4"] = i res = requests.post(url, data = ans, headers = headers) score = int(re.findall(score_pattern, res.text)[0]) if not score == 85: break

**Expected:** The script's inputs and assumptions match the target.

### exploitation: crack

Run the documented crack script with challenge-specific values.

```python
import requests
import re

url = "http://{target_ip}:13030/"
headers = {
    "Cookie": "travel_photo=CENSORED; session=CENSORED",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/{target_ip} Safari/537.36 Edg/{target_ip}",
}

score_pattern = r'本次测验总得分为 (\d*)。达到 100 分获取第二个 flag'

ans = {
    "q1": "3A204",
    "q2": 2682,
    "q3": "程序员的自我修养",
    "q4": 336,
    "q5": "6e90b6",
    "q6": 1833
}

# for i in range(1, 10000):
#     print(i)
#     ans["q4"] = i
#     res = requests.post(url, data = ans, headers = headers)
#     score = int(re.findall(score_pattern, res.text)[0])
#     if not score == 85:
#         break

for i in range(1, 10000):
    print(i)
    ans["q6"] = i
    res = requests.post(url, data = ans, headers = headers)
    score = int(re.findall(score_pattern, res.text)[0])
    if not score == 95:
        break
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `USTC-Hackergame/hackergame2024-writeups`
- Path: `players/inuEbisu/catquiz/crack.py`
- Commit: `deb6fa3f906e2d0e905f5de5b12757d89f54f812`
- URL: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/players/inuEbisu/catquiz/crack.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
