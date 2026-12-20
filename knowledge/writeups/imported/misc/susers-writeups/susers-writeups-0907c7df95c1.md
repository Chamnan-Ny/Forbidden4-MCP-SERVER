# traffic

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E7D7EEBC08B85790`
> Repository: susers/Writeups
> Original path: 2017/厦门邀请赛/Misc/traffic/Writeup.md
> Source: https://github.com/susers/Writeups/blob/2b7977525e55889777895ac24b38ec87ca923d70/2017/厦门邀请赛/Misc/traffic/Writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2017
**Difficulty:** 

## Description

Step 1 比较难以捉摸,直接说步骤,要先发现开始icmp包中大量充斥的a字符串及heiheiehei!的提示 Step 2 数据隐藏在icmp包的长度中,提取下数据 Step 3 每个减42！ XXX

## Concept

Step 1 比较难以捉摸,直接说步骤,要先发现开始icmp包中大量充斥的a字符串及heiheiehei!的提示 Step 2 数据隐藏在icmp包的长度中,提取下数据 Step 3 每个减42！ XXX

## Objective

Reproduce the documented solution for traffic and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Steps
- Steps (command 2)

## Tools

tshark

## Phases

### analysis: Steps

Step 1 比较难以捉摸,直接说步骤,要先发现开始icmp包中大量充斥的a字符串及heiheiehei!的提示 Step 2 数据隐藏在icmp包的长度中,提取下数据 Step 3 每个减42！ XXX

```bash
tshark -r 2.pcapng -Y 'icmp && ip.src == {target_ip}' -T fields -e frame.len|tr '\n' ','
144,150,139,145,165,91,109,151,122,113,106,119,93,167,
```

### analysis: Steps (command 2)

Step 1 比较难以捉摸,直接说步骤,要先发现开始icmp包中大量充斥的a字符串及heiheiehei!的提示 Step 2 数据隐藏在icmp包的长度中,提取下数据 Step 3 每个减42！ XXX

```bash
In [1]: flag = ''

In [2]: for i in (144,150,139,145,165,91,109,151,122,113,106,119,93,167):
   ...:     flag += chr(i-42)
   ...:

In [3]: print flag
<REDACTED_FLAG>
```

## Source

- Repository: `susers/Writeups`
- Path: `2017/厦门邀请赛/Misc/traffic/Writeup.md`
- Commit: `2b7977525e55889777895ac24b38ec87ca923d70`
- URL: https://github.com/susers/Writeups/blob/2b7977525e55889777895ac24b38ec87ca923d70/2017/厦门邀请赛/Misc/traffic/Writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
