---
id: challenge-optinseltrace-2-64d5e2
name: OpTinselTrace-2
description: 威胁参与者在 S3 存储桶位置找到的二进制文件的 MD5 和是多少？ 在日志文件中，关注到 \optinseltrace2-cloudtrail\eu-west-2\2023\11\27\949622803460_CloudTrail_eu-west-2_20231127T0650Z_Ztna6Dl7FYVZ1LTR.json 在其中注意到 "Host": "papa-noel.s3.eu-west-2.amazonaws.com" 在搜索过程中，在 Virustotal 注意到 存在一个二进制样本 https://www.virustotal.com/gui/file/b15b02994c1c454571f877f9a0b99d06231f7b33f90bcca911e8845ab1ab5e55 62d5c1f1f9020c98f97d8085b9456b05
category: crypto
triggers: [optinseltrace-2, rsa, ctf 11]
tools: [file, sherlock]
artifacts: [.json]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-ctf11-98dfd07cca03
source_type: challenge
version: 1.0.0
level: technique
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# OpTinselTrace-2

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-ctf11-98dfd07cca03.json` (`TECH-04A7DA6942937D8D`)
**Source validation:** `imported`

## When to use

- OpTinselTrace-2
- rsa
- CTF 11

## Steps

### 1. Task 1

威胁参与者在 S3 存储桶位置找到的二进制文件的 MD5 和是多少？ 在日志文件中，关注到 \optinseltrace2-cloudtrail\eu-west-2\2023\11\27\949622803460_CloudTrail_eu-west-2_20231127T0650Z_Ztna6Dl7FYVZ1LTR.json 在其中注意到 "Host": "papa-noel.s3.eu-west-2.amazonaws.com" 在搜索过程中，在 Virustotal 注意到 存在一个二进制样本 https://www.virustotal.com/gui/file/b15b02994c1c454571f877f9a0b99d06231f7b33f90bcca911e8845ab1ab5e55 62d5c1f1f9020c98f97d8085b9456b05 Documented artifact: { "eventVersion": "1.09", "userIdentity": { "type": "AssumedRole", "principalId": "AROA52GPOBQCCJKRKBE3A:access-analyzer", "arn": "arn:aws:sts::949622803460:assumed-role/AWSServiceRoleForAccessAnalyzer/access-analyzer", "accountId": "949622803460", "accessKeyId": "ASIA52GPOBQCNQMZ455V", "sessionContext": { "sessionIssuer": { "type": "Role", "principalId": "AROA52GPOBQCCJKRKBE3A", "arn": "arn:aws:iam::949622803460:role/aws-service-role/access-analyzer.amazonaws.com/AWSServiceRoleForAccessAnalyzer", "accountId": "949622803460", "userName": "AWSServiceRoleForAccessAnalyzer" }, "attributes

### 2. Task 1 (command 2)

威胁参与者在 S3 存储桶位置找到的二进制文件的 MD5 和是多少？ 在日志文件中，关注到 \optinseltrace2-cloudtrail\eu-west-2\2023\11\27\949622803460_CloudTrail_eu-west-2_20231127T0650Z_Ztna6Dl7FYVZ1LTR.json 在其中注意到 "Host": "papa-noel.s3.eu-west-2.amazonaws.com" 在搜索过程中，在 Virustotal 注意到 存在一个二进制样本 https://www.virustotal.com/gui/file/b15b02994c1c454571f877f9a0b99d06231f7b33f90bcca911e8845ab1ab5e55 62d5c1f1f9020c98f97d8085b9456b05 Documented artifact: ## Task 2 > 威胁参与者开始自动检索我们公开的 S3 存储桶内容的时间是几点？ TODO 不做了，一大坨的屎

### 3. Task 1 (command 3)

威胁参与者在 S3 存储桶位置找到的二进制文件的 MD5 和是多少？ 在日志文件中，关注到 \optinseltrace2-cloudtrail\eu-west-2\2023\11\27\949622803460_CloudTrail_eu-west-2_20231127T0650Z_Ztna6Dl7FYVZ1LTR.json 在其中注意到 "Host": "papa-noel.s3.eu-west-2.amazonaws.com" 在搜索过程中，在 Virustotal 注意到 存在一个二进制样本 https://www.virustotal.com/gui/file/b15b02994c1c454571f877f9a0b99d06231f7b33f90bcca911e8845ab1ab5e55 62d5c1f1f9020c98f97d8085b9456b05 Documented artifact: ## Task 3 > 威胁参与者完成自动检索我们公开的 S3 存储桶内容的时间是几点？

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
