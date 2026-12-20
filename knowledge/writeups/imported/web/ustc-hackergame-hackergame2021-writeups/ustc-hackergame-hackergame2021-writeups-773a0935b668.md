# FLAG 助力大红包

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3D90AB3D41C7C0C5`
> Repository: USTC-Hackergame/hackergame2021-writeups
> Original path: official/FLAG 助力大红包/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2021-writeups/blob/080dd9779d857ac1f1483688c8b1892b038f6da2/official/FLAG%20助力大红包/README.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** Unknown
**Difficulty:** 

## Description

题目分类：web 题目分值：200 题目链接：http://{target_ip}:10888/?token=<REDACTED_SECRET> “听说没？【大砍刀】平台又双叒做活动啦！参与活动就送 0.5 个 flag 呢，攒满 1 个 flag 即可免费提取！” “还有这么好的事情？我也要参加！” “快点吧！我已经拿到 flag 了呢！再不参加 flag 就要发完了呢。” “那怎么才能参加呢？” “这还不简单！点击下面的链接就行” 公告：本题在小概率情况下会产生操作时间限制无法重置的现象，表现为一直显示“操作速度太快了，请稍后再试！”，现已修复，请大家重新点击按钮后稍等几秒钟即可恢复。

## Concept

题目分类：web 题目分值：200 题目链接：http://{target_ip}:10888/?token=<REDACTED_SECRET> “听说没？【大砍刀】平台又双叒做活动啦！参与活动就送 0.5 个 flag 呢，攒满 1 个 flag 即可免费提取！” “还有这么好的事情？我也要参加！” “快点吧！我已经拿到 flag 了呢！再不参加 flag 就要发完了呢。” “那怎么才能参加呢？” “这还不简单！点击下面的链接就行” 公告：本题在小概率情况下会产生操作时间限制无法重置的现象，表现为一直显示“操作速度太快了，请稍后再试！”，现已修复，请大家重新点击按钮后稍等几秒钟即可恢复。

## Objective

Reproduce the documented solution for FLAG 助力大红包 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 解法
- 解法 (command 2)

## Tools

python

## Phases

### analysis: 解法

应当可以很容易发现，用户通过点击助力按钮，即可积攒 Flag 。但是题目写出会对源地址进行检查， 位于同一个 /8 网络内的用户只能助力一次。（一个 /8 网段内的所有 IP 地址的第一个字节是相同的。很容易可以知道， IPv4 中至多只有 256 个 /8 网段。 其实，如果对 Flag 数量进行多项式拟合，可以发现 flag 数量为一精确的二次函数： 即便没有上面这一步，应当可以很快意识（也许很难）到使用好友助力或使用代理池是不可行的，这是由于不是全部 IPv4 /8 地址块是可用的。这包括： 1. RFC1700 定义的 0.0.0.0/8 和回环地址 {target_ip}/8。 2. RFC1918 定义的私有地址 {target_ip}/8、{target_ip}/16 ，{target_ip}/12 3. RFC3171 定义的组播地址 {target_ip}/4 4. RFC1700 定义的保留地址 {target_ip}/4 5. 用于特殊网络的 {target_ip}/8 , {target_ip}/8 以及 {target_ip}/8 6. 美国国防部宣告的大量 IPv4 /8 网段，例如 6.0.0

Documented artifact:
flag = (-0.0000076*(count-256)^2+1)

### analysis: 解法 (command 2)

应当可以很容易发现，用户通过点击助力按钮，即可积攒 Flag 。但是题目写出会对源地址进行检查， 位于同一个 /8 网络内的用户只能助力一次。（一个 /8 网段内的所有 IP 地址的第一个字节是相同的。很容易可以知道， IPv4 中至多只有 256 个 /8 网段。 其实，如果对 Flag 数量进行多项式拟合，可以发现 flag 数量为一精确的二次函数： 即便没有上面这一步，应当可以很快意识（也许很难）到使用好友助力或使用代理池是不可行的，这是由于不是全部 IPv4 /8 地址块是可用的。这包括： 1. RFC1700 定义的 0.0.0.0/8 和回环地址 {target_ip}/8。 2. RFC1918 定义的私有地址 {target_ip}/8、{target_ip}/16 ，{target_ip}/12 3. RFC3171 定义的组播地址 {target_ip}/4 4. RFC1700 定义的保留地址 {target_ip}/4 5. 用于特殊网络的 {target_ip}/8 , {target_ip}/8 以及 {target_ip}/8 6. 美国国防部宣告的大量 IPv4 /8 网段，例如 6.0.0

```python
import requests
from requests.api import head
import time

url = ""

for i in range(0,256):
    ip = f"{i}.1.1.1"
    ret = requests.post(url, data={"ip": ip}, headers={"X-Forwarded-For": ip})
    time.sleep(1.2)
    print(i)
```

## Source

- Repository: `USTC-Hackergame/hackergame2021-writeups`
- Path: `official/FLAG 助力大红包/README.md`
- Commit: `080dd9779d857ac1f1483688c8b1892b038f6da2`
- URL: https://github.com/USTC-Hackergame/hackergame2021-writeups/blob/080dd9779d857ac1f1483688c8b1892b038f6da2/official/FLAG%20助力大红包/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
