# En Pass

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D3D1396045E1DF17`
> Repository: munazzir/Tryhackme-Writeup
> Original path: En-Pass.md
> Source: https://github.com/munazzir/Tryhackme-Writeup/blob/f5799777a1fc5c44d51eb2ec9c9408bc57a4d90e/En-Pass.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Write-up for Tryhackme room En-Pass. Difficulty Level - Medium Nmap scan on machine IP website hosted on port 8001, lets do more enumeration on that running gobuster on website. when i further look into "/zip" directory, i keep getting word "sadman" looks like it rabbit hole. keep directory brute-force the web directory you eventually find this endpoint "/web/resources/infoseek/configure/key" which have SSH key. download the key, it is encrypted i use john to decrypt but no luck. so we move to reg.php which we saw earlier. looks like it need some data input I'm not developer don't have much understanding about javascript but when we read through code can see, we cannot enter letters or numbers input data SUM should be "9" input should be separate by comma ",". apart from these information i needed some help to understand. after entering above string we get password, it can be the passphr

## Concept

Write-up for Tryhackme room En-Pass. Difficulty Level - Medium Nmap scan on machine IP website hosted on port 8001, lets do more enumeration on that running gobuster on website. when i further look into "/zip" directory, i keep getting word "sadman" looks like it rabbit hole. keep directory brute-force the web directory you eventually find this endpoint "/web/resources/infoseek/configure/key" which have SSH key. download the key, it is encrypted i use john to decrypt but no luck. so we move to reg.php which we saw earlier. looks like it need some data input I'm not developer don't have much understanding about javascript but when we read through code can see, we cannot enter letters or numbers input data SUM should be "9" input should be separate by comma ",". apart from these information i needed some help to understand. after entering above string we get password, it can be the passphr

## Objective

Reproduce the documented solution for En Pass and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Privilege Escalation

## Tools

nmap, gobuster, burpsuite, python, file, john

## Phases

### privilege_escalation: Privilege Escalation

when we do basic enumeration we can see python script in "/opt" directory which run by root. when we look for the file in /tmp we can't find it. so run PSPY, find hidden proccess. it execute file and delete it, so we can create file with same name and set SUID to "/bin/bash". first create file and add our payload. save this file as any name, then we need to create loop which will replace original "file.yml" with our payload. wait some time or till you get error then exit. above command give root

**Expected:** !!python/object/apply:os.system ["chmod 4777 /bin/bash"]
...
bash -p

## Source

- Repository: `munazzir/Tryhackme-Writeup`
- Path: `En-Pass.md`
- Commit: `f5799777a1fc5c44d51eb2ec9c9408bc57a4d90e`
- URL: https://github.com/munazzir/Tryhackme-Writeup/blob/f5799777a1fc5c44d51eb2ec9c9408bc57a4d90e/En-Pass.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
