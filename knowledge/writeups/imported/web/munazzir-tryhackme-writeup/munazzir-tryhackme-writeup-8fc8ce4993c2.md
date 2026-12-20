# Archangel

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EABDCDF76D9EA099`
> Repository: munazzir/Tryhackme-Writeup
> Original path: Archangel.md
> Source: https://github.com/munazzir/Tryhackme-Writeup/blob/f5799777a1fc5c44d51eb2ec9c9408bc57a4d90e/Archangel.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `lfi`
**Platform:** Unknown
**Difficulty:** 

## Description

write-up for Tryhackme room Archangel. Difficulty Level - Easy Start with nmap scan we will find hostname in website add it to "/etc/hosts" and enter hostname in browser and you will get different website. Run gobuster on that website. there is robots.txt file when we check the file notice some mentioned PHP file. there is button in that webpage when we click we notice it reading some file, it could read to LFI. we cant directly read PHP file so we need to convert it to base64 you can check Cheat Sheet here. after base64 decode we can view html view of the page. To read any files we need "/var/www/html/development\_testing" included in URL, as hint suggest to get shell we need to poision the apache logs. you can learn about it in tryhackme this room LFI Basics. read the log with this URL then start the burpsuit and capture the session and poison and get shell. add this command in "User-A

## Concept

write-up for Tryhackme room Archangel. Difficulty Level - Easy Start with nmap scan we will find hostname in website add it to "/etc/hosts" and enter hostname in browser and you will get different website. Run gobuster on that website. there is robots.txt file when we check the file notice some mentioned PHP file. there is button in that webpage when we click we notice it reading some file, it could read to LFI. we cant directly read PHP file so we need to convert it to base64 you can check Cheat Sheet here. after base64 decode we can view html view of the page. To read any files we need "/var/www/html/development\_testing" included in URL, as hint suggest to get shell we need to poision the apache logs. you can learn about it in tryhackme this room LFI Basics. read the log with this URL then start the burpsuit and capture the session and poison and get shell. add this command in "User-A

## Objective

Reproduce the documented solution for Archangel and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Privileged Escalation

## Tools

nmap, gobuster, netcat, file

## Phases

### privilege_escalation: Privileged Escalation

There is folder name "secret" and there is backup file with belong to root, when we run it we get error. if we able exploit the PATH with file name "cp" we can get to root. now need to HOME path to our current location. Finally Root. as usual Happy Hacking!!

```bash
export PATH=/home/archangel/secret/:$PATH
```

## Source

- Repository: `munazzir/Tryhackme-Writeup`
- Path: `Archangel.md`
- Commit: `f5799777a1fc5c44d51eb2ec9c9408bc57a4d90e`
- URL: https://github.com/munazzir/Tryhackme-Writeup/blob/f5799777a1fc5c44d51eb2ec9c9408bc57a4d90e/Archangel.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
