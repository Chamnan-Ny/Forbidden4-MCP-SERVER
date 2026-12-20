# Walkthrough

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0220F0778BC95FCD`
> Repository: jesusgavancho/ctf11
> Original path: Hackthebox/Soluciones/Machines/Easy/Love/Walkthrough.md
> Source: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Machines/Easy/Love/Walkthrough.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF 11
**Difficulty:** 

## Description

2, enumerate the web page and services. (*2*), check the http service port 443, 5000 Get the request code 403 Forbidden. \3, get the user shell. Like before, we have known the user admin's credit and we know the admin login page. So let's just login it and check it. Let's come to exploit database and check some useful poc for us. Voting System 1.0 - File Upload RCE (Authenticated Remote Code Execution) It looks very prefect for us and we can bind it to our shell. After making appropriate modifications, we can get user shell. By check the history file ,we get curl {target_ip}:8000/dControl.zip -o dControl.zip These registry keys tell windows that a user of any privilege can install .msi files are NT AUTHORITY\SYSTEM. So all I need to do is create a malicious .msi file, and run it. 这些注册表项告诉 Windows 任何权限的用户都可以安装 NT AUTHORITY\SYSTEM 下的.msi文件。所以我需要做的就是创建一个恶意.msi文件并运行它。 So, we can use msfvenom

## Concept

2, enumerate the web page and services. (*2*), check the http service port 443, 5000 Get the request code 403 Forbidden. \3, get the user shell. Like before, we have known the user admin's credit and we know the admin login page. So let's just login it and check it. Let's come to exploit database and check some useful poc for us. Voting System 1.0 - File Upload RCE (Authenticated Remote Code Execution) It looks very prefect for us and we can bind it to our shell. After making appropriate modifications, we can get user shell. By check the history file ,we get curl {target_ip}:8000/dControl.zip -o dControl.zip These registry keys tell windows that a user of any privilege can install .msi files are NT AUTHORITY\SYSTEM. So all I need to do is create a malicious .msi file, and run it. 这些注册表项告诉 Windows 任何权限的用户都可以安装 NT AUTHORITY\SYSTEM 下的.msi文件。所以我需要做的就是创建一个恶意.msi文件并运行它。 So, we can use msfvenom

## Objective

Reproduce the documented solution for Walkthrough and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

curl, python, file, smbclient

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
80/tcp http http-title: Voting System using PHP
443/tcp ssl/http
445/tcp SMB
3306/tcp mysql
5000/tcp http
7680/tcp pando-pub

staging.love.htb

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
There is a **Voting System** Login Page.
We didnot have any credits, but we can try some default creds.
Very sad, there is no useful defaults.
So let's check other services.

But we can search some exploits about the version of Voting System using PHP.

So crazy, there are so many search result and most of them are high-level danger. :)

Thus, I would choose a rce vulner:
Voting System 1.0 - Remote Code Execution (Unauthenticated)
http://love.htb/admin

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```bash
smbclient -L {target_ip}

Password for [WORKGROUP\wither]:
session setup failed: NT_STATUS_ACCESS_DENIED

It need the auth!
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```bash
mysql -h {target_ip}

ERROR 2002 (HY000): Received error packet before completion of TLS handshake. The authenticity of the following error cannot be verified: 1130 - Host '{target_ip}' is not allowed to connect to this MariaDB server
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

Documented artifact:
There is a file scan service and we need to input our file url.
Let's try and see what can we get.

It worked, so that means we can use it to check the port 5000 or 443 to find something we are forbiddened.

Then we can find 5000 port has a service of Password Dashboard.
Thus we get a password: 
<REDACTED_SECRET> Admin Creds admin: @LoveIsInTheAir!!!!**

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

**Expected:** Enumeration 
After looking around the filesystem a bit manually, I opted to run WinPEAS. After cloning the repo to my VM, I went into the directory with winPEAS.exe and started a Python web server (python3 -m http.server 80).

## Source

- Repository: `jesusgavancho/ctf11`
- Path: `Hackthebox/Soluciones/Machines/Easy/Love/Walkthrough.md`
- Commit: `01e0979f6ff8b9a2c2e1c1184691caa743fb06ba`
- URL: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Machines/Easy/Love/Walkthrough.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
