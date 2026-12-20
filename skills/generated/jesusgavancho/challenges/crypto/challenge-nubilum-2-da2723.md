---
id: challenge-nubilum-2-da2723
name: Nubilum-2
description: 攻击者 (TA) 用于渗透 Forela 的 AWS 账户的初始 IP 地址是什么？ 解压后，日志文件存放在 nubilum_2\949622803460\CloudTrail 目录下，按照不同的节点存放有 json 格式的日志文件 首先，先对所有请求的 userAgent 进行提取 得到 resource-explorer-2.amazonaws.com Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/{target_ip} Safari/537.36 [S3Console/0.4, aws-internal/3 aws-sdk-java/1.12.488 Linux/5.10.197-164.748.amzn2int.x86_64 OpenJDK_64-Bit_Server_VM/25.372-b08 java/1.8.0_372 vendor/Oracle_Corporation cfg/retry-mode/standard] cloudtrail.amazonaws.com s3.amazonaws.com [aws-cli/2.0.30 Python/3.7.7 Windows/10 botocore/2.0.0dev34] [S3Consol
category: crypto
triggers: [nubilum-2, general, ctf 11]
tools: [curl, python, sherlock]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-ctf11-6f79b7901469
source_type: challenge
version: 1.0.0
level: technique
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Nubilum-2

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-ctf11-6f79b7901469.json` (`TECH-49B753623F3E98D9`)
**Source validation:** `imported`

## When to use

- Nubilum-2
- general
- CTF 11

## Steps

### 1. Task 1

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

**Expected:** 在其中找到不合理的请求 ... 因为这个常用于编写脚本进行恶意攻击 通过 `userAgent` 即可定位到具体的 `sourceIPAddress` ... 得到 ... 查看 `2023-11-02T14:43:01Z` 这一条日志 `\us-east-1\02\949622803460_CloudTrail_us-east-1_20231102T1450Z_kBa7hfxgwxghPxsW.json` 的信息 ... TODO 做不出来

### 2. Task 1 (command 2)

攻击者 (TA) 用于渗透 Forela 的 AWS 账户的初始 IP 地址是什么？ 解压后，日志文件存放在 nubilum_2\949622803460\CloudTrail 目录下，按照不同的节点存放有 json 格式的日志文件 首先，先对所有请求的 userAgent 进行提取 得到 resource-explorer-2.amazonaws.com Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/{target_ip} Safari/537.36 [S3Console/0.4, aws-internal/3 aws-sdk-java/1.12.488 Linux/5.10.197-164.748.amzn2int.x86_64 OpenJDK_64-Bit_Server_VM/25.372-b08 java/1.8.0_372 vendor/Oracle_Corporation cfg/retry-mode/standard] cloudtrail.ama Documented artifact: ## Task 2 >TA 访问的第一个记录的 s3 对象的时间、文件名和账户 ID 是什么？ 使用脚本定位 `res["sourceIPAddress"] == "{target_ip}"` 的记录时间

**Expected:** 在其中找到不合理的请求 ... 因为这个常用于编写脚本进行恶意攻击 通过 `userAgent` 即可定位到具体的 `sourceIPAddress` ... 得到 ... 查看 `2023-11-02T14:43:01Z` 这一条日志 `\us-east-1\02\949622803460_CloudTrail_us-east-1_20231102T1450Z_kBa7hfxgwxghPxsW.json` 的信息 ... TODO 做不出来

### 3. Task 1 (command 3)

攻击者 (TA) 用于渗透 Forela 的 AWS 账户的初始 IP 地址是什么？ 解压后，日志文件存放在 nubilum_2\949622803460\CloudTrail 目录下，按照不同的节点存放有 json 格式的日志文件 首先，先对所有请求的 userAgent 进行提取 得到 resource-explorer-2.amazonaws.com Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/{target_ip} Safari/537.36 [S3Console/0.4, aws-internal/3 aws-sdk-java/1.12.488 Linux/5.10.197-164.748.amzn2int.x86_64 OpenJDK_64-Bit_Server_VM/25.372-b08 java/1.8.0_372 vendor/Oracle_Corporation cfg/retry-mode/standard] cloudtrail.ama Documented artifact: ## Task 3 > 最少有多少个访问密钥遭到破坏？

**Expected:** 在其中找到不合理的请求 ... 因为这个常用于编写脚本进行恶意攻击 通过 `userAgent` 即可定位到具体的 `sourceIPAddress` ... 得到 ... 查看 `2023-11-02T14:43:01Z` 这一条日志 `\us-east-1\02\949622803460_CloudTrail_us-east-1_20231102T1450Z_kBa7hfxgwxghPxsW.json` 的信息 ... TODO 做不出来

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
