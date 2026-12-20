# Nubilum-2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-49B753623F3E98D9`
> Repository: jesusgavancho/ctf11
> Original path: Hackthebox/Soluciones/Sherlocks/Nubilum-2/index.md
> Source: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Sherlocks/Nubilum-2/index.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** CTF 11
**Difficulty:** 

## Description

攻击者 (TA) 用于渗透 Forela 的 AWS 账户的初始 IP 地址是什么？ 解压后，日志文件存放在 nubilum_2\949622803460\CloudTrail 目录下，按照不同的节点存放有 json 格式的日志文件 首先，先对所有请求的 userAgent 进行提取 得到 resource-explorer-2.amazonaws.com Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/{target_ip} Safari/537.36 [S3Console/0.4, aws-internal/3 aws-sdk-java/1.12.488 Linux/5.10.197-164.748.amzn2int.x86_64 OpenJDK_64-Bit_Server_VM/25.372-b08 java/1.8.0_372 vendor/Oracle_Corporation cfg/retry-mode/standard] cloudtrail.amazonaws.com s3.amazonaws.com [aws-cli/2.0.30 Python/3.7.7 Windows/10 botocore/2.0.0dev34] [S3Console/0.4, aws-internal/3 aws-sdk-java/1.12.488 Linux/5.10.196-163.744.amzn2int.x86_64 OpenJDK_64-Bit_Server_VM/25.372-b08 java/1.8.0_372 vendor/Oracle_Corporation cfg/retry-mode/standard] AWS Internal Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:109.0) Gecko/20100101 Firefox/119.0 access-analyzer.amazo

## Concept

攻击者 (TA) 用于渗透 Forela 的 AWS 账户的初始 IP 地址是什么？ 解压后，日志文件存放在 nubilum_2\949622803460\CloudTrail 目录下，按照不同的节点存放有 json 格式的日志文件 首先，先对所有请求的 userAgent 进行提取 得到 resource-explorer-2.amazonaws.com Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/{target_ip} Safari/537.36 [S3Console/0.4, aws-internal/3 aws-sdk-java/1.12.488 Linux/5.10.197-164.748.amzn2int.x86_64 OpenJDK_64-Bit_Server_VM/25.372-b08 java/1.8.0_372 vendor/Oracle_Corporation cfg/retry-mode/standard] cloudtrail.amazonaws.com s3.amazonaws.com [aws-cli/2.0.30 Python/3.7.7 Windows/10 botocore/2.0.0dev34] [S3Console/0.4, aws-internal/3 aws-sdk-java/1.12.488 Linux/5.10.196-163.744.amzn2int.x86_64 OpenJDK_64-Bit_Server_VM/25.372-b08 java/1.8.0_372 vendor/Oracle_Corporation cfg/retry-mode/standard] AWS Internal Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:109.0) Gecko/20100101 Firefox/119.0 access-analyzer.amazo

## Objective

Reproduce the documented solution for Nubilum-2 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Task 1
- Task 1 (command 2)
- Task 1 (command 3)

## Tools

curl, python, sherlock

## Phases

### analysis: Task 1

攻击者 (TA) 用于渗透 Forela 的 AWS 账户的初始 IP 地址是什么？ 解压后，日志文件存放在 nubilum_2\949622803460\CloudTrail 目录下，按照不同的节点存放有 json 格式的日志文件 首先，先对所有请求的 userAgent 进行提取 得到 resource-explorer-2.amazonaws.com Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/{target_ip} Safari/537.36 [S3Console/0.4, aws-internal/3 aws-sdk-java/1.12.488 Linux/5.10.197-164.748.amzn2int.x86_64 OpenJDK_64-Bit_Server_VM/25.372-b08 java/1.8.0_372 vendor/Oracle_Corporation cfg/retry-mode/standard] cloudtrail.ama

```python
import os
import json

def get_json_files(directory):
    json_files = []
    for item in os.listdir(directory):
        path = os.path.join(directory, item)
        if os.path.isfile(path) and path.endswith(".json"):
            json_files.append(path)
        elif os.path.isdir(path):
            json_files.extend(get_json_files(path))
    return json_files

json_files = get_json_files(os.getcwd())

records = []
for log in json_files:
    with open(log, "r") as f:
        res = json.load(f)["Records"][0]
        if type(res) == dict:
            record = res["userAgent"]
            if record in records:
                continue
            else:
                records.append(record)

print("\n".join(records))
```

**Expected:** 在其中找到不合理的请求
...
因为这个常用于编写脚本进行恶意攻击

通过 `userAgent` 即可定位到具体的 `sourceIPAddress`
...
得到
...
查看 `2023-11-02T14:43:01Z` 这一条日志 `\us-east-1\02\949622803460_CloudTrail_us-east-1_20231102T1450Z_kBa7hfxgwxghPxsW.json` 的信息
...
TODO 做不出来

### analysis: Task 1 (command 2)

攻击者 (TA) 用于渗透 Forela 的 AWS 账户的初始 IP 地址是什么？ 解压后，日志文件存放在 nubilum_2\949622803460\CloudTrail 目录下，按照不同的节点存放有 json 格式的日志文件 首先，先对所有请求的 userAgent 进行提取 得到 resource-explorer-2.amazonaws.com Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/{target_ip} Safari/537.36 [S3Console/0.4, aws-internal/3 aws-sdk-java/1.12.488 Linux/5.10.197-164.748.amzn2int.x86_64 OpenJDK_64-Bit_Server_VM/25.372-b08 java/1.8.0_372 vendor/Oracle_Corporation cfg/retry-mode/standard] cloudtrail.ama

Documented artifact:
## Task 2

>TA 访问的第一个记录的 s3 对象的时间、文件名和账户 ID 是什么？

使用脚本定位 `res["sourceIPAddress"] == "{target_ip}"` 的记录时间

**Expected:** 在其中找到不合理的请求
...
因为这个常用于编写脚本进行恶意攻击

通过 `userAgent` 即可定位到具体的 `sourceIPAddress`
...
得到
...
查看 `2023-11-02T14:43:01Z` 这一条日志 `\us-east-1\02\949622803460_CloudTrail_us-east-1_20231102T1450Z_kBa7hfxgwxghPxsW.json` 的信息
...
TODO 做不出来

### analysis: Task 1 (command 3)

攻击者 (TA) 用于渗透 Forela 的 AWS 账户的初始 IP 地址是什么？ 解压后，日志文件存放在 nubilum_2\949622803460\CloudTrail 目录下，按照不同的节点存放有 json 格式的日志文件 首先，先对所有请求的 userAgent 进行提取 得到 resource-explorer-2.amazonaws.com Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/{target_ip} Safari/537.36 [S3Console/0.4, aws-internal/3 aws-sdk-java/1.12.488 Linux/5.10.197-164.748.amzn2int.x86_64 OpenJDK_64-Bit_Server_VM/25.372-b08 java/1.8.0_372 vendor/Oracle_Corporation cfg/retry-mode/standard] cloudtrail.ama

Documented artifact:
## Task 3

> 最少有多少个访问密钥遭到破坏？

**Expected:** 在其中找到不合理的请求
...
因为这个常用于编写脚本进行恶意攻击

通过 `userAgent` 即可定位到具体的 `sourceIPAddress`
...
得到
...
查看 `2023-11-02T14:43:01Z` 这一条日志 `\us-east-1\02\949622803460_CloudTrail_us-east-1_20231102T1450Z_kBa7hfxgwxghPxsW.json` 的信息
...
TODO 做不出来

## Source

- Repository: `jesusgavancho/ctf11`
- Path: `Hackthebox/Soluciones/Sherlocks/Nubilum-2/index.md`
- Commit: `01e0979f6ff8b9a2c2e1c1184691caa743fb06ba`
- URL: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Sherlocks/Nubilum-2/index.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
