# 签到

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FFDC426F279CA06D`
> Repository: USTC-Hackergame/hackergame2024-writeups
> Original path: players/H503mc/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/players/H503mc/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `file_upload`
**Platform:** Unknown
**Difficulty:** 

## Description

只要最后四位能被16整除就行 完整表达式 (1|2|3|4|5|6|7|8|9|0)*(0000|0016|0032|0048|0064|0080|0096|0112|0128|0144|0160|0176|0192|0208|0224|0240|0256|0272|0288|0304|0320|0336|0352|0368|0384|0400|0416|0432|0448|0464|0480|0496|0512|0528|0544|0560|0576|0592|0608|0624|0640|0656|0672|0688|0704|0720|0736|0752|0768|0784|0800|0816|0832|0848|0864|0880|0896|0912|0928|0944|0960|0976|0992|1008|1024|1040|1056|1072|1088|1104|1120|1136|1152|1168|1184|1200|1216|1232|1248|1264|1280|1296|1312|1328|1344|1360|1376|1392|1408|1424|1440|1456|1472|1488|1504|1520|1536|1552|1568|1584|1600|1616|1632|1648|1664|1680|1696|1712|1728|1744|1760|1776|1792|1808|1824|1840|1856|1872|1888|1904|1920|1936|1952|1968|1984|2000|2016|2032|2048|2064|2080|2

## Concept

只要最后四位能被16整除就行 完整表达式 (1|2|3|4|5|6|7|8|9|0)*(0000|0016|0032|0048|0064|0080|0096|0112|0128|0144|0160|0176|0192|0208|0224|0240|0256|0272|0288|0304|0320|0336|0352|0368|0384|0400|0416|0432|0448|0464|0480|0496|0512|0528|0544|0560|0576|0592|0608|0624|0640|0656|0672|0688|0704|0720|0736|0752|0768|0784|0800|0816|0832|0848|0864|0880|0896|0912|0928|0944|0960|0976|0992|1008|1024|1040|1056|1072|1088|1104|1120|1136|1152|1168|1184|1200|1216|1232|1248|1264|1280|1296|1312|1328|1344|1360|1376|1392|1408|1424|1440|1456|1472|1488|1504|1520|1536|1552|1568|1584|1600|1616|1632|1648|1664|1680|1696|1712|1728|1744|1760|1776|1792|1808|1824|1840|1856|1872|1888|1904|1920|1936|1952|1968|1984|2000|2016|2032|2048|2064|2080|2

## Objective

Reproduce the documented solution for 签到 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 转账又失败
- What DBus Gonna Do?

## Tools

python, file

## Phases

### analysis: 转账又失败

第一问和第二问一样 第一问只要revert就好，第二问调用transfer没限制gas，都可以直接assert停掉BatchTransfer合约执行

Documented artifact:
// SPDX-License-Identifier: MIT
pragma solidity ^0.7.0;

contract a{
    fallback() external payable {
        assert(false);
    }
}

### analysis: What DBus Gonna Do?

Google 可知如何调用DBus

```bash
#!/bin/sh
gdbus call -y -d cn.edu.ustc.lug.hack.FlagService \
              -o /cn/edu/ustc/lug/hack/FlagService \
              -m cn.edu.ustc.lug.hack.FlagService.GetFlag1 \
              "@s 'Please give me flag1'"
```

## Source

- Repository: `USTC-Hackergame/hackergame2024-writeups`
- Path: `players/H503mc/README.md`
- Commit: `deb6fa3f906e2d0e905f5de5b12757d89f54f812`
- URL: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/players/H503mc/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
