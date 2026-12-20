# 猫咪问答 Pro Max

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1DBFF1C23CFFAC80`
> Repository: USTC-Hackergame/hackergame2021-writeups
> Original path: official/猫咪问答 Pro Max/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2021-writeups/blob/080dd9779d857ac1f1483688c8b1892b038f6da2/official/猫咪问答%20Pro%20Max/README.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

题目分类：general 题目分值：100 题目链接：http://{target_ip}:10001/?token=<REDACTED_SECRET> 我猛然一看，就猛然看到这个猫咪问答，我直呼我直呼，上次看到这么这么的发言还是上次，这问答属于是典型的典型了，我之前还没发现，当我发现的时候我已经发现了，这问答就像一个问答，问答的内容充满了内容，我不禁感慨了一句感慨：希望下次看到这么这么的猫咪问答是下次。 提示：解出谜题不需要是科大在校学生。解题遇到困难？你可以参考 2018 年猫咪问答题解 和 2020 年猫咪问答++ 题解。

## Concept

题目分类：general 题目分值：100 题目链接：http://{target_ip}:10001/?token=<REDACTED_SECRET> 我猛然一看，就猛然看到这个猫咪问答，我直呼我直呼，上次看到这么这么的发言还是上次，这问答属于是典型的典型了，我之前还没发现，当我发现的时候我已经发现了，这问答就像一个问答，问答的内容充满了内容，我不禁感慨了一句感慨：希望下次看到这么这么的猫咪问答是下次。 提示：解出谜题不需要是科大在校学生。解题遇到困难？你可以参考 2018 年猫咪问答题解 和 2020 年猫咪问答++ 题解。

## Objective

Reproduce the documented solution for 猫咪问答 Pro Max and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 第五题
- 第一题

## Tools

python

## Phases

### analysis: 第五题

「不严格遵循协议规范的操作着实令人生厌，好在 IETF 于 2021 年成立了 Protocol Police 以监督并惩戒所有违背 RFC 文档的行为个体。假如你发现了某位同学可能违反了协议规范，根据 Protocol Police 相关文档中规定的举报方法，你应该将你的举报信发往何处？」 与去年的鸽子题一脉相承的搞笑 RFC 题。搜索 "RFC protocol police"，优秀的搜索引擎可以给出正确的 RFC 编号：rfc8962。全文搜索 "report"，可以找到： 所以答案为 /dev/null。

Documented artifact:
6.  Reporting Offenses
   Send all your reports of possible violations and all tips about
   wrongdoing to /dev/null.  The Protocol Police are listening and will
   take care of it.

### analysis: 第一题

「2017 年，中科大信息安全俱乐部（SEC@USTC）并入中科大 Linux 用户协会（USTCLUG）。目前，信息安全俱乐部的域名（sec.ustc.edu.cn）已经无法访问，但你能找到信息安全俱乐部的社团章程在哪一天的会员代表大会上通过的吗？」 第一题的争议可能比较大，出题人也看到了向我们吐槽的邮件。 说到获取已经下线的网站的内容，有过相关了解的同学肯定会去 Web Archive 等相关网站去找。如果不知道的话，搜索引擎搜 "sec.ustc.edu.cn"（带双引号），也可以找到页面 ，从而在原站的首页找到相关内容。 中国科学技术大学学生信息安全俱乐部（以下简称“信息安全俱乐部”）是由中国科学技术大学对信息安全感兴趣、学习和研究信息安全的本科生、研究生自发组建的，由信息科学技术学院网络信息安全系（筹）提供专业指导的，开展信息安全领域相关活动的学生社团。（详见信息安全俱乐部社团章程) 本章程在 2015 年 5 月 4 日，经会员代表大会审议通过。 可能有些同学会发现无法访问上面的链接，在其他地方找不到答案。这个时候并不等于这道题无解，因为爆破答案也可以是猫咪问答的一部分。

```python
import requests
import datetime

s = requests.Session()
s.get("http://{target_ip}:10001/?token=")

date = datetime.date(2017, 12, 31)  # 从 2017/12/31 开始向前推
delta = datetime.timedelta(days=1)
while True:
    datestr = date.strftime("%Y%m%d")
    ret = s.post("http://{target_ip}:10001/", {
        "q1": datestr,
        "q2": "5",
        "q3": "Development Team of Library",
        "q4": "13",
        "q5": "/dev/null"
    })
    if "没有全部答对" in ret.text:
        print(datestr, "❌")
    else:
        print(datestr, "✅")
        break
    date = date - delta
```

## Source

- Repository: `USTC-Hackergame/hackergame2021-writeups`
- Path: `official/猫咪问答 Pro Max/README.md`
- Commit: `080dd9779d857ac1f1483688c8b1892b038f6da2`
- URL: https://github.com/USTC-Hackergame/hackergame2021-writeups/blob/080dd9779d857ac1f1483688c8b1892b038f6da2/official/猫咪问答%20Pro%20Max/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
