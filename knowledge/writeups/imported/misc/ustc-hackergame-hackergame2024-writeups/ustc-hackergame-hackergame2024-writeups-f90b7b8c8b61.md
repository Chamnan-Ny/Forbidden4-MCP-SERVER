# 犬戎's Writeup for Hackergame 2024

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0D5D309DB3485399`
> Repository: USTC-Hackergame/hackergame2024-writeups
> Original path: players/inuEbisu/writeup.md
> Source: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/players/inuEbisu/writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

其实做的时候是打算打完了洋洋洒洒写一篇博客的，但完赛了发现对于看过龙书的人来说简直 trivial 所以瞬间就不想写了。:(

## Concept

其实做的时候是打算打完了洋洋洒洒写一篇博客的，但完赛了发现对于看过龙书的人来说简直 trivial 所以瞬间就不想写了。:(

## Objective

Reproduce the documented solution for 犬戎's Writeup for Hackergame 2024 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- PowerfulShell
- 禁止内卷
- 禁止内卷 (command 2)

## Tools

python

## Phases

### exploitation: PowerfulShell

可是我拿到 0 了耶

```bash
__=~                    # /players
___=$[]                 # 0
____=$-                 # hB

${__:7:1}               # s
${____:___:1}           # h
${__:7:1}${____:___:1}  # sh
```

### analysis: 禁止内卷

替换 app.py 没什么好说的； 但笑点解析： 因为我偷懒直接输出 answers 变量而不是 answers.json 了，结果拿到的数据全是零蛋！然后我还没反应过来 sanitize 其实是在 app.py 里进行的，以为 answers.json 肯定也被 sanitize 过（有笨蛋） 总之是另寻他路了；ls 了一下发现有个 prerun.py，看一下发现有这两行 然后我的手就直接伸到 /flag 那里去了：

```python
with open("/flag") as f: 
    flag = f.read().strip()
```

**Expected:** [37, 43, 32, 38, 58, 52, 45, 46, 0, 0, 0, 0, 30, 36, 50, 49, 36, 53, 36, 49, 30, 45, 46, 54, 30, 20, 30, 49, 52, 45, 30, 12, 24, 30, 34, 0, 35, 36, 32, 34, 37, 0, 32, 0, 0, 0, 0, 36, 60]

### analysis: 禁止内卷 (command 2)

替换 app.py 没什么好说的； 但笑点解析： 因为我偷懒直接输出 answers 变量而不是 answers.json 了，结果拿到的数据全是零蛋！然后我还没反应过来 sanitize 其实是在 app.py 里进行的，以为 answers.json 肯定也被 sanitize 过（有笨蛋） 总之是另寻他路了；ls 了一下发现有个 prerun.py，看一下发现有这两行 然后我的手就直接伸到 /flag 那里去了：

```python
flag = open("/flag", "r").read()
flash(f"评测成功，你的平方差为 {flag}")
```

**Expected:** [37, 43, 32, 38, 58, 52, 45, 46, 0, 0, 0, 0, 30, 36, 50, 49, 36, 53, 36, 49, 30, 45, 46, 54, 30, 20, 30, 49, 52, 45, 30, 12, 24, 30, 34, 0, 35, 36, 32, 34, 37, 0, 32, 0, 0, 0, 0, 36, 60]

## Source

- Repository: `USTC-Hackergame/hackergame2024-writeups`
- Path: `players/inuEbisu/writeup.md`
- Commit: `deb6fa3f906e2d0e905f5de5b12757d89f54f812`
- URL: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/players/inuEbisu/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
