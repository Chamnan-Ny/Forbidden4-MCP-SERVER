# Madness

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1106CAA797202BE2`
> Repository: munazzir/Tryhackme-Writeup
> Original path: Madness.md
> Source: https://github.com/munazzir/Tryhackme-Writeup/blob/f5799777a1fc5c44d51eb2ec9c9408bc57a4d90e/Madness.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

This is a write-up for tryhackme room name UltraTech https://tryhackme.com/room/madness Deploy machine and start scanning also check all the provided resources. In main page you can see the image, download run exiftool and steghide by doing that we can find hidden "password.txt" file. cat the file and get the password. okay now we have password just by looking around, we didn't even initiate nmap scan on the target. lets go to scan NMAP SCAN nmap -A -oN initial {target_ip} it seem only 2 ports are running, a website is running in port 80 let's take a look in apache default web page we can notice some unusual thing, a image you can clearly see image name "thm.jpg" we can download it when we try to open file we cannot because its file type is "DATA" , so we need to use hexeditor and change the signature value, you can find some of signature value here https://en.wikipedia.org/wiki/List\_

## Concept

This is a write-up for tryhackme room name UltraTech https://tryhackme.com/room/madness Deploy machine and start scanning also check all the provided resources. In main page you can see the image, download run exiftool and steghide by doing that we can find hidden "password.txt" file. cat the file and get the password. okay now we have password just by looking around, we didn't even initiate nmap scan on the target. lets go to scan NMAP SCAN nmap -A -oN initial {target_ip} it seem only 2 ports are running, a website is running in port 80 let's take a look in apache default web page we can notice some unusual thing, a image you can clearly see image name "thm.jpg" we can download it when we try to open file we cannot because its file type is "DATA" , so we need to use hexeditor and change the signature value, you can find some of signature value here https://en.wikipedia.org/wiki/List\_

## Objective

Reproduce the documented solution for Madness and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

nmap, burpsuite, wget, python, file, exiftool, steghide

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
wget http://{target_ip}/thm.jpg
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```text
#!/usr/bin python3
import requests

c = 1
url = "http://{target_ip}/th1s_1s_h1dd3n?secret=" 

for i in range (0, 100):
        payload = (url) + str(c) 
        c += 1

        r= requests.post(payload)
        if str("That is wrong!") in str(r.text):
                continue
        else:
                print(r.text)
                break
```

## Source

- Repository: `munazzir/Tryhackme-Writeup`
- Path: `Madness.md`
- Commit: `f5799777a1fc5c44d51eb2ec9c9408bc57a4d90e`
- URL: https://github.com/munazzir/Tryhackme-Writeup/blob/f5799777a1fc5c44d51eb2ec9c9408bc57a4d90e/Madness.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
