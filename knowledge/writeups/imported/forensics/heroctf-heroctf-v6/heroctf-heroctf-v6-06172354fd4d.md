# Tenant trouble

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-480A2D957AD2A70C`
> Repository: HeroCTF/HeroCTF_v6
> Original path: Forensics/Tenant_trouble/README.md
> Source: https://github.com/HeroCTF/HeroCTF_v6/blob/2908eb81a8677da569a6a6b0007de8afcda3de20/Forensics/Tenant_trouble/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** HeroCTF V 6
**Difficulty:** 

## Description

It seems that a user account has been compromised, could you identify the account in question and the start of the attack? (The IP addresses in the file have been replaced by a random set of addresses, so don't try anything on these IP addresses) sha256 : 3bfe375726cbae2ba4b74ede74e057f4777d80925650b899119fb27055d7c70a Format : <REDACTED_FLAG>

## Concept

It seems that a user account has been compromised, could you identify the account in question and the start of the attack? (The IP addresses in the file have been replaced by a random set of addresses, so don't try anything on these IP addresses) sha256 : 3bfe375726cbae2ba4b74ede74e057f4777d80925650b899119fb27055d7c70a Format : <REDACTED_FLAG>

## Objective

Reproduce the documented solution for Tenant trouble and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solve
- Solve (command 2)
- Solve (command 3)

## Tools

file

## Phases

### exploitation: Solve

The file given is a csv file with the following header: Those logs looks like to be about login, you can see successfull and failed attempt to login. To have a better understanding of the logs you need to do a Statistic analysis on few fields. How many different user is there ? When does the logs start/end ? How many event per month ? How many failed/succeeded ? USER reparition: There is 8 user account Date range : The date range start from January,01 and goes until October, 25. Event reparition

```bash
cat winchester77_signin_logs_2024.csv | cut -d"," -f3 | sort | uniq
catherine.debourgh@winchester77.onmicrosoft.com
charles.bingley@winchester77.onmicrosoft.com
elizabeth.bennet@winchester77.onmicrosoft.com
fiztwilliam.darcy@winchester77.onmicrosoft.com
george.wickham@winchester77.onmicrosoft.com
jane.bennet@winchester77.onmicrosoft.com
lydia.bennet@winchester77.onmicrosoft.com
mister.bennet@winchester77.onmicrosoft.com
UserId

cat winchester77_signin_logs_2024.csv | cut -d"," -f3 | sort | uniq | wc -l
9
```

**Expected:** $ head -n 1 winchester77_signin_logs_2024.csv 
CreationTime,Operation,UserId,ObjectId,ResultStatus,ClientIP,AppId,RequestId,CorrelationId

**Fallback:** When does the logs start/end ? How many event per month ? How many failed/succeeded ? USER reparition: There is 8 user account Date range : The date range start from January,01 and goes until October, 25.

### exploitation: Solve (command 2)

The file given is a csv file with the following header: Those logs looks like to be about login, you can see successfull and failed attempt to login. To have a better understanding of the logs you need to do a Statistic analysis on few fields. How many different user is there ? When does the logs start/end ? How many event per month ? How many failed/succeeded ? USER reparition: There is 8 user account Date range : The date range start from January,01 and goes until October, 25. Event reparition

```bash
cat winchester77_signin_logs_2024.csv | cut -d"," -f1 | head -n 2
CreationTime
2024-01-01T08:20:33Z

cat winchester77_signin_logs_2024.csv | cut -d"," -f1 | tail -n 1
2024-10-25T17:53:20Z
```

**Expected:** $ head -n 1 winchester77_signin_logs_2024.csv 
CreationTime,Operation,UserId,ObjectId,ResultStatus,ClientIP,AppId,RequestId,CorrelationId

**Fallback:** When does the logs start/end ? How many event per month ? How many failed/succeeded ? USER reparition: There is 8 user account Date range : The date range start from January,01 and goes until October, 25.

### exploitation: Solve (command 3)

The file given is a csv file with the following header: Those logs looks like to be about login, you can see successfull and failed attempt to login. To have a better understanding of the logs you need to do a Statistic analysis on few fields. How many different user is there ? When does the logs start/end ? How many event per month ? How many failed/succeeded ? USER reparition: There is 8 user account Date range : The date range start from January,01 and goes until October, 25. Event reparition

```bash
cat winchester77_signin_logs_2024.csv | cut -d"-" -f1,2 | sort | uniq -c
    192 2024-01
    169 2024-02
    164 2024-03
    182 2024-04
    224 2024-05
    188 2024-06
    216 2024-07
    216 2024-08
    214 2024-09
    182 2024-10
```

**Expected:** $ head -n 1 winchester77_signin_logs_2024.csv 
CreationTime,Operation,UserId,ObjectId,ResultStatus,ClientIP,AppId,RequestId,CorrelationId

**Fallback:** When does the logs start/end ? How many event per month ? How many failed/succeeded ? USER reparition: There is 8 user account Date range : The date range start from January,01 and goes until October, 25.

## Source

- Repository: `HeroCTF/HeroCTF_v6`
- Path: `Forensics/Tenant_trouble/README.md`
- Commit: `2908eb81a8677da569a6a6b0007de8afcda3de20`
- URL: https://github.com/HeroCTF/HeroCTF_v6/blob/2908eb81a8677da569a6a6b0007de8afcda3de20/Forensics/Tenant_trouble/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
