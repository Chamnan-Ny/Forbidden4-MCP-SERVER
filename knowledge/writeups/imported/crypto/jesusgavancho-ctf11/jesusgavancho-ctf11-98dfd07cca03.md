# OpTinselTrace-2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-04A7DA6942937D8D`
> Repository: jesusgavancho/ctf11
> Original path: Hackthebox/Soluciones/Sherlocks/OpTinselTrace-2/index.md
> Source: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Sherlocks/OpTinselTrace-2/index.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** CTF 11
**Difficulty:** 

## Description

威胁参与者在 S3 存储桶位置找到的二进制文件的 MD5 和是多少？ 在日志文件中，关注到 \optinseltrace2-cloudtrail\eu-west-2\2023\11\27\949622803460_CloudTrail_eu-west-2_20231127T0650Z_Ztna6Dl7FYVZ1LTR.json 在其中注意到 "Host": "papa-noel.s3.eu-west-2.amazonaws.com" 在搜索过程中，在 Virustotal 注意到 存在一个二进制样本 https://www.virustotal.com/gui/file/b15b02994c1c454571f877f9a0b99d06231f7b33f90bcca911e8845ab1ab5e55 62d5c1f1f9020c98f97d8085b9456b05

## Concept

威胁参与者在 S3 存储桶位置找到的二进制文件的 MD5 和是多少？ 在日志文件中，关注到 \optinseltrace2-cloudtrail\eu-west-2\2023\11\27\949622803460_CloudTrail_eu-west-2_20231127T0650Z_Ztna6Dl7FYVZ1LTR.json 在其中注意到 "Host": "papa-noel.s3.eu-west-2.amazonaws.com" 在搜索过程中，在 Virustotal 注意到 存在一个二进制样本 https://www.virustotal.com/gui/file/b15b02994c1c454571f877f9a0b99d06231f7b33f90bcca911e8845ab1ab5e55 62d5c1f1f9020c98f97d8085b9456b05

## Objective

Reproduce the documented solution for OpTinselTrace-2 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Task 1
- Task 1 (command 2)
- Task 1 (command 3)

## Tools

file, sherlock

## Phases

### analysis: Task 1

威胁参与者在 S3 存储桶位置找到的二进制文件的 MD5 和是多少？ 在日志文件中，关注到 \optinseltrace2-cloudtrail\eu-west-2\2023\11\27\949622803460_CloudTrail_eu-west-2_20231127T0650Z_Ztna6Dl7FYVZ1LTR.json 在其中注意到 "Host": "papa-noel.s3.eu-west-2.amazonaws.com" 在搜索过程中，在 Virustotal 注意到 存在一个二进制样本 https://www.virustotal.com/gui/file/b15b02994c1c454571f877f9a0b99d06231f7b33f90bcca911e8845ab1ab5e55 62d5c1f1f9020c98f97d8085b9456b05

Documented artifact:
{
    "eventVersion": "1.09",
    "userIdentity": {
        "type": "AssumedRole",
        "principalId": "AROA52GPOBQCCJKRKBE3A:access-analyzer",
        "arn": "arn:aws:sts::949622803460:assumed-role/AWSServiceRoleForAccessAnalyzer/access-analyzer",
        "accountId": "949622803460",
        "accessKeyId": "ASIA52GPOBQCNQMZ455V",
        "sessionContext": {
            "sessionIssuer": {
                "type": "Role",
                "principalId": "AROA52GPOBQCCJKRKBE3A",
                "arn": "arn:aws:iam::949622803460:role/aws-service-role/access-analyzer.amazonaws.com/AWSServiceRoleForAccessAnalyzer",
                "accountId": "949622803460",
                "userName": "AWSServiceRoleForAccessAnalyzer"
            },
            "attributes": {
                "creationDate": "2023-11-27T06:48:50Z",
                "mfaAuthenticated": "false"
            }
        },
        "invokedBy": "access-analyzer.amazonaws.com"
    },
    "eventTime": "2023-11-27T06:48:53Z",
    "eventSource": "s3.amazonaws.com",
    "eventName": "GetBucketLocation",
    "awsRegion": "e

### analysis: Task 1 (command 2)

威胁参与者在 S3 存储桶位置找到的二进制文件的 MD5 和是多少？ 在日志文件中，关注到 \optinseltrace2-cloudtrail\eu-west-2\2023\11\27\949622803460_CloudTrail_eu-west-2_20231127T0650Z_Ztna6Dl7FYVZ1LTR.json 在其中注意到 "Host": "papa-noel.s3.eu-west-2.amazonaws.com" 在搜索过程中，在 Virustotal 注意到 存在一个二进制样本 https://www.virustotal.com/gui/file/b15b02994c1c454571f877f9a0b99d06231f7b33f90bcca911e8845ab1ab5e55 62d5c1f1f9020c98f97d8085b9456b05

Documented artifact:
## Task 2

> 威胁参与者开始自动检索我们公开的 S3 存储桶内容的时间是几点？

TODO 不做了，一大坨的屎

### analysis: Task 1 (command 3)

威胁参与者在 S3 存储桶位置找到的二进制文件的 MD5 和是多少？ 在日志文件中，关注到 \optinseltrace2-cloudtrail\eu-west-2\2023\11\27\949622803460_CloudTrail_eu-west-2_20231127T0650Z_Ztna6Dl7FYVZ1LTR.json 在其中注意到 "Host": "papa-noel.s3.eu-west-2.amazonaws.com" 在搜索过程中，在 Virustotal 注意到 存在一个二进制样本 https://www.virustotal.com/gui/file/b15b02994c1c454571f877f9a0b99d06231f7b33f90bcca911e8845ab1ab5e55 62d5c1f1f9020c98f97d8085b9456b05

Documented artifact:
## Task 3

> 威胁参与者完成自动检索我们公开的 S3 存储桶内容的时间是几点？

## Source

- Repository: `jesusgavancho/ctf11`
- Path: `Hackthebox/Soluciones/Sherlocks/OpTinselTrace-2/index.md`
- Commit: `01e0979f6ff8b9a2c2e1c1184691caa743fb06ba`
- URL: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Sherlocks/OpTinselTrace-2/index.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
