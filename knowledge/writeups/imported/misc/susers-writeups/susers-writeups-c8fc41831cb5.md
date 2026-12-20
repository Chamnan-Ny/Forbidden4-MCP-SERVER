# Write up

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A501C8C7FBDB006D`
> Repository: susers/Writeups
> Original path: 2017/EIS/Misc/DNS 101/Write-up.md
> Source: https://github.com/susers/Writeups/blob/2b7977525e55889777895ac24b38ec87ca923d70/2017/EIS/Misc/DNS%20101/Write-up.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** 2017
**Difficulty:** 

## Description

根据DNS服务器中信息 发现可疑域名z.flag.src.edu-info.edu.cn 一路追踪下去发现一连串类似0riebri3pouprlaxl8miachlupiugoev.zzzzzzz.flag.src.edu-info.edu.cn的可疑域名 写个脚本一路跟踪到最后 得到flag id 得到flag

## Concept

根据DNS服务器中信息 发现可疑域名z.flag.src.edu-info.edu.cn 一路追踪下去发现一连串类似0riebri3pouprlaxl8miachlupiugoev.zzzzzzz.flag.src.edu-info.edu.cn的可疑域名 写个脚本一路跟踪到最后 得到flag id 得到flag

## Objective

Reproduce the documented solution for Write up and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Steps
- Steps (command 2)
- Steps (command 3)

## Tools

python, dig

## Phases

### analysis: Steps

根据DNS服务器中信息 发现可疑域名z.flag.src.edu-info.edu.cn 一路追踪下去发现一连串类似0riebri3pouprlaxl8miachlupiugoev.zzzzzzz.flag.src.edu-info.edu.cn的可疑域名 写个脚本一路跟踪到最后 得到flag id 得到flag

Documented artifact:
oot in ~/Desktop/dns λ dig what.is.my.flag.src.edu-info.edu.cn ANY

; > DiG 9.10.3-P4-Debian > what.is.my.flag.src.edu-info.edu.cn ANY
;; global options: +cmd
;; Got answer:
;; ->>HEADER> DiG 9.10.3-P4-Debian > n.flag.src.edu-

**Expected:** [127.0.0.1] out: zlar4eslumoafroa8piucrlawouy4est.zzzzzzz.flag.src.edu-info.edu.cn. 600 IN RRSIG	NSEC 8 7 600 20171130040422 20171031034712 57636 src.edu-info.edu.cn. Wf8Ui/VNGycXG1cRtm55haAZfMUkgROSWvqIKtnxlY9hSPjMJK85CWPY 5CmbCjyePJ3zQ9nnOc6g9G6w2Q2Ys/lODCjmnfXKkRRu1GZW0WuT9DVt X14t5zKyMJT+/Zb4slRMuB7pm2T/BZL5zDZieD5jQBWIcFc3HFsueXPc iD8=
[127.0.0.1] out: zlar4eslumoafroa8piucrlawouy4est.zzzzzzz.flag.src.edu-info.edu.cn. 600 IN NSEC flag-id-ztfrneclyudrfq3e6endq5.zzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzz.zzzzzzz.flag.src.edu-info.edu.cn. TXT RRSIG NSEC
[127.0.0.1] out: zlar4eslumoafroa8piucrlawouy4est.zzzzzzz.flag.src.edu-info.edu.cn. 1 IN	TXT "flag-id-[...].flag.src.edu-info.edu.cn. TXT"
[127.0.0.1] out:

### analysis: Steps (command 2)

根据DNS服务器中信息 发现可疑域名z.flag.src.edu-info.edu.cn 一路追踪下去发现一连串类似0riebri3pouprlaxl8miachlupiugoev.zzzzzzz.flag.src.edu-info.edu.cn的可疑域名 写个脚本一路跟踪到最后 得到flag id 得到flag

```python
#!/usr/bin/env python
# -*- coding: utf-8 -*-
# @Date    : 2017/10/28 15:10
# @Author  : Xu
# @Site    : https://xuccc.github.io/
# @Version : $

from fabric.api import run,env
import re
p = re.compile('NSEC (\w{32})')

env.hosts = ['127.0.0.1']
env.user = 'root'
env.password = 'toor'

def dns(data):
    info =run('dig @dns.src.edu-info.edu.cn  %s.zzzzzzz.flag.src.edu-info.edu.cn any' \
        % data)
    return  re.findall(p,info)[0]

def main():
    data = '3iesplewoefrluwl69ieqo2driefr0u2'
    while True:
        tmp = dns(data)
        data = tmp
        # raw_input('=====================================================')
```

**Expected:** [127.0.0.1] out: zlar4eslumoafroa8piucrlawouy4est.zzzzzzz.flag.src.edu-info.edu.cn. 600 IN RRSIG	NSEC 8 7 600 20171130040422 20171031034712 57636 src.edu-info.edu.cn. Wf8Ui/VNGycXG1cRtm55haAZfMUkgROSWvqIKtnxlY9hSPjMJK85CWPY 5CmbCjyePJ3zQ9nnOc6g9G6w2Q2Ys/lODCjmnfXKkRRu1GZW0WuT9DVt X14t5zKyMJT+/Zb4slRMuB7pm2T/BZL5zDZieD5jQBWIcFc3HFsueXPc iD8=
[127.0.0.1] out: zlar4eslumoafroa8piucrlawouy4est.zzzzzzz.flag.src.edu-info.edu.cn. 600 IN NSEC flag-id-ztfrneclyudrfq3e6endq5.zzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzz.zzzzzzz.flag.src.edu-info.edu.cn. TXT RRSIG NSEC
[127.0.0.1] out: zlar4eslumoafroa8piucrlawouy4est.zzzzzzz.flag.src.edu-info.edu.cn. 1 IN	TXT "flag-id-[...].flag.src.edu-info.edu.cn. TXT"
[127.0.0.1] out:

### analysis: Steps (command 3)

根据DNS服务器中信息 发现可疑域名z.flag.src.edu-info.edu.cn 一路追踪下去发现一连串类似0riebri3pouprlaxl8miachlupiugoev.zzzzzzz.flag.src.edu-info.edu.cn的可疑域名 写个脚本一路跟踪到最后 得到flag id 得到flag

```bash
flag-id-ztfrneclyudrfq3e6endq5.zzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzz.zzzzzzz.flag.src.edu-info.edu.cn. 1 IN RRSIG TXT 8 8 1 20171130040836 20171031034712 57636 src.edu-info.edu.cn. mVmG3c+cqwIpSoy0pBcBA29RdYh4xH4CrASK7KlFwi7mB//fqndI5608 P71ykYVgKYmhgDHlfvbhvBzdFperO26BVnD/6Mj/yyIJyVE0uwPqgtoW ZkVJsjQVfCGF9CZua976ulL2DJMEpEuMty0KrM421hahw6MxFdOQCtSk 3PE=
flag-id-ztfrneclyudrfq3e6endq5.zzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzz.zzzzzzz.flag.src.edu-info.edu.cn. 600 IN RRSIG NSEC 8 8 600 20171201002042 20171031232042 57636 src.edu-info.edu.cn. lbZmKLwsn7D8ZIn3cafKadyug1W5Nz21YyCtvG5eZt6LdohPTeQjGw+Y Jbcx3Fig1x7UUplBnhlPm/3rAEHUgqQa4tB9FgoJBnXXy/INjG05GC53 Z4arQqjEIdYEcZ3AFJFStpSNkcj7CkyOhA0M2DifwlMnVfIh04DLl3GK MR4=
flag-id-ztfrneclyudrfq3e6endq5.zzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzz.zzzzzzz.flag.src.edu-info.edu.cn. 600 IN NSEC g.zzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzz.zzzzzzz.flag.src.edu-info.edu.cn. TXT RRSIG NSEC
flag-id-ztfrneclyudrfq3e6endq5.zzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzz.zzzzzzz.flag.src.edu-info.edu.cn. 1 IN TXT "<REDACTED_FLAG>"
```

**Expected:** [127.0.0.1] out: zlar4eslumoafroa8piucrlawouy4est.zzzzzzz.flag.src.edu-info.edu.cn. 600 IN RRSIG	NSEC 8 7 600 20171130040422 20171031034712 57636 src.edu-info.edu.cn. Wf8Ui/VNGycXG1cRtm55haAZfMUkgROSWvqIKtnxlY9hSPjMJK85CWPY 5CmbCjyePJ3zQ9nnOc6g9G6w2Q2Ys/lODCjmnfXKkRRu1GZW0WuT9DVt X14t5zKyMJT+/Zb4slRMuB7pm2T/BZL5zDZieD5jQBWIcFc3HFsueXPc iD8=
[127.0.0.1] out: zlar4eslumoafroa8piucrlawouy4est.zzzzzzz.flag.src.edu-info.edu.cn. 600 IN NSEC flag-id-ztfrneclyudrfq3e6endq5.zzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzz.zzzzzzz.flag.src.edu-info.edu.cn. TXT RRSIG NSEC
[127.0.0.1] out: zlar4eslumoafroa8piucrlawouy4est.zzzzzzz.flag.src.edu-info.edu.cn. 1 IN	TXT "flag-id-[...].flag.src.edu-info.edu.cn. TXT"
[127.0.0.1] out:

## Source

- Repository: `susers/Writeups`
- Path: `2017/EIS/Misc/DNS 101/Write-up.md`
- Commit: `2b7977525e55889777895ac24b38ec87ca923d70`
- URL: https://github.com/susers/Writeups/blob/2b7977525e55889777895ac24b38ec87ca923d70/2017/EIS/Misc/DNS%20101/Write-up.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
