# Broker

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F772ED838300D32F`
> Repository: munazzir/Tryhackme-Writeup
> Original path: Broker.md
> Source: https://github.com/munazzir/Tryhackme-Writeup/blob/f5799777a1fc5c44d51eb2ec9c9408bc57a4d90e/Broker.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Write-up for Tryhackme room Broker. Difficulty Level - Medium As we can see website is running on port 8161, when we can browse to port we can see service called "ActiveMQ" which look little old. as you can see there is admin login link try to login with standerd credential one these cred will work,after login first thought to check the exploit database. looks like its vulnerable for Directory Traversal, we could upload webshell to "/fileserver" you can download webshell here tennc, or if you using kali as your OS we already have webshell in your PC just use this command to locate. I will be uploading shell using "cURL" you can use curl or burpsuit for upload the shell. if you want to check file uploaded correctly we can curl file and see the result. looks like webshell uploaded correctly, but we can't execute it in /fileserver so we need to move to folder which we can execute for that w

## Concept

Write-up for Tryhackme room Broker. Difficulty Level - Medium As we can see website is running on port 8161, when we can browse to port we can see service called "ActiveMQ" which look little old. as you can see there is admin login link try to login with standerd credential one these cred will work,after login first thought to check the exploit database. looks like its vulnerable for Directory Traversal, we could upload webshell to "/fileserver" you can download webshell here tennc, or if you using kali as your OS we already have webshell in your PC just use this command to locate. I will be uploading shell using "cURL" you can use curl or burpsuit for upload the shell. if you want to check file uploaded correctly we can curl file and see the result. looks like webshell uploaded correctly, but we can't execute it in /fileserver so we need to move to folder which we can execute for that w

## Objective

Reproduce the documented solution for Broker and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Privilege Escalation

## Tools

nmap, curl, netcat, python, file

## Phases

### privilege_escalation: Privilege Escalation

lets see which command user can perform with sudo permission type "sudo -l" we can execute subscribe.py in /opt directory which we have write permission also that mean all need to add small code or completely replace it and we will get root shell from it. add above code and save the file and execute with "sudo". we finally root. Happy Hacking!!!

**Expected:** import os

os.system("bash")

## Source

- Repository: `munazzir/Tryhackme-Writeup`
- Path: `Broker.md`
- Commit: `f5799777a1fc5c44d51eb2ec9c9408bc57a4d90e`
- URL: https://github.com/munazzir/Tryhackme-Writeup/blob/f5799777a1fc5c44d51eb2ec9c9408bc57a4d90e/Broker.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
