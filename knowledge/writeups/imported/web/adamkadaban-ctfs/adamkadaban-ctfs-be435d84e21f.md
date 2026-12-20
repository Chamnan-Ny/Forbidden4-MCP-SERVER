# Enumeration

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A8216B68AF3C4A4D`
> Repository: Adamkadaban/CTFs
> Original path: 3.Boxes/TryHackMe/Agent T/README.md
> Source: https://github.com/Adamkadaban/CTFs/blob/ea683463e77d8867fb31dae4cb4fa6dd3da68852/3.Boxes/TryHackMe/Agent%20T/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** TryHackMe
**Difficulty:** 

## Description

nmap -sC -sV {target_ip} -oN init.nmap I also ran a full port-scan here, but nothing else showed up. For a while, I was doing directory scanning and subdomain enumeration, which also didn't really find anything.

## Concept

nmap -sC -sV {target_ip} -oN init.nmap I also ran a full port-scan here, but nothing else showed up. For a while, I was doing directory scanning and subdomain enumeration, which also didn't really find anything.

## Objective

Reproduce the documented solution for Enumeration and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- nmap
- Nikto

## Tools

nmap, nikto, burpsuite, file

## Phases

### analysis: nmap

nmap -sC -sV {target_ip} -oN init.nmap I also ran a full port-scan here, but nothing else showed up. For a while, I was doing directory scanning and subdomain enumeration, which also didn't really find anything.

```bash
Nmap scan report for {target_ip}
Host is up (0.12s latency).
Not shown: 999 closed ports
PORT   STATE    SERVICE VERSION
80/tcp filtered http
```

**Expected:** showed up.

### analysis: Nikto

I typically never run Nikto, but my scanning wasn't showing anything, and neither were burp or my manual webpage exploration. nikto -h http://{target_ip} Here, we can see a header titled X-Powered-By with the contents PHP/8.1.0-dev It looks like this version of PHP is vulnerable to Remote Code Execution through a backdoor. I looked up an exploit with searchsploit and downloaded it with searchsploit -m php/webapps/49933.py Running this exploit and entering the hostname gets us a reverse shell. F

Documented artifact:
- Nikto v2.1.5
---------------------------------------------------------------------------
+ Target IP:          {target_ip}
+ Target Hostname:    {target_ip}
+ Target Port:        80
+ Start Time:         2022-12-10 23:27:48 (GMT-5)
---------------------------------------------------------------------------
+ Server: No banner retrieved
+ Retrieved x-powered-by header: PHP/8.1.0-dev
+ The anti-clickjacking X-Frame-Options header is not present.
+ No CGI Directories found (use '-C all' to force check all possible dirs)
+ OSVDB-44056: /sips/sipssys/users/a/admin/user: SIPS v0.2.2 allows user account info (including password) to be retrieved remotely.
+ OSVDB-27071: /phpimageview.php?pic=javascript:alert(8754): PHP Image View 1.0 is vulnerable to Cross Site Scripting (XSS).  http://www.cert.org/advisories/CA-2000-02.html.
+ OSVDB-3931: /myphpnuke/links.php?op=MostPopular&ratenum=[script]alert(document.cookie);[/script]&ratetype=percent: myphpnuke is vulnerable to Cr

**Expected:** showing anything, and neither were burp or my manual webpage exploration.

## Source

- Repository: `Adamkadaban/CTFs`
- Path: `3.Boxes/TryHackMe/Agent T/README.md`
- Commit: `ea683463e77d8867fb31dae4cb4fa6dd3da68852`
- URL: https://github.com/Adamkadaban/CTFs/blob/ea683463e77d8867fb31dae4cb4fa6dd3da68852/3.Boxes/TryHackMe/Agent%20T/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
