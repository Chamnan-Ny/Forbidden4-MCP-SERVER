# Web shell upload via Content-Type restriction bypass

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4E8ABB4AB015E5FA`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/File-Upload-Vulnerabilities/FUV-2/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/File-Upload-Vulnerabilities/FUV-2/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Web shell upload via Content-Type restriction bypass! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Web shell upload via Content-Type restriction bypass! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Web shell upload via Content-Type restriction bypass and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation
- Exploitation (command 2)

## Tools

burpsuite, curl, file

## Phases

### exploitation: Exploitation

Home page: Login as user wiener: In the previous lab, we found the image upload function is vulnerable. Let's upload a normal image file and intercept the request via Burp Suite: As you can see, we're sending a POST request to /my-account/avatar, and the Content-Type is image/jpeg. Let's forward that request: It said that the file has been uploaded. Next, we can try to upload a PHP web shell one liner, and intercept the request: Now, the Content-Type is changed to application/x-php. But notice w

### exploitation: Exploitation (command 2)

Home page: Login as user wiener: In the previous lab, we found the image upload function is vulnerable. Let's upload a normal image file and intercept the request via Burp Suite: As you can see, we're sending a POST request to /my-account/avatar, and the Content-Type is image/jpeg. Let's forward that request: It said that the file has been uploaded. Next, we can try to upload a PHP web shell one liner, and intercept the request: Now, the Content-Type is changed to application/x-php. But notice w

Documented artifact:
┌──(root🌸siunam)-[~/ctf/Portswigger-Labs/File-Upload-Vulnerabilities/FUV-2]
└─# curl https://0aae00cf048ad257c40c7f24001d009d.web-security-academy.net/files/avatars/webshell.php --get --data-urlencode "cmd=cat /home/carlos/secret"
cn37DQhyNzu7Z80CzayF9giYekMXdTDC

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/File-Upload-Vulnerabilities/FUV-2/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/File-Upload-Vulnerabilities/FUV-2/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
