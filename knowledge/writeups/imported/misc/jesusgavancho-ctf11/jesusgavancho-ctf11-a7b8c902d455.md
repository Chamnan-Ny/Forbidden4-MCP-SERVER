# Walkthrough

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6E8DCC8C22BE1330`
> Repository: jesusgavancho/ctf11
> Original path: Hackthebox/Soluciones/Machines/Easy/LinkVortex/Walkthrough.md
> Source: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Machines/Easy/LinkVortex/Walkthrough.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF 11
**Difficulty:** 

## Description

1,Recon Page check From http://linkvortex.htb/ghost/#/signin, I found the login page and can also get the version of ghost 5.58 And also, I get the sitemap Very luckily, I found that. In this place, .git/HEAD should be our target. Then we successfully get the .git Dump git repo on dev subdomain with git-dumper. git-dumper http://dev.linkvortex.htb/.git/ ./git-repo-dump Then we can found the admin certification ./git-repo-dump/ghost/core/test/regression/api/admin/authentication.test.js We have known the version of ghost v5.58.0 By searching this version, I found Ghost vulnerable to arbitrary file read via symlinks in content import CVE-2023-40028 Then we get the certification and we can use ssh to connect it. 2, shell as root We can just read the script rwxr--r-- 1 root root 745 Nov 1 08:46 /opt/ghost/clean_symlink.sh This Bash script is designed to check if an incoming link (possibly a s

## Concept

1,Recon Page check From http://linkvortex.htb/ghost/#/signin, I found the login page and can also get the version of ghost 5.58 And also, I get the sitemap Very luckily, I found that. In this place, .git/HEAD should be our target. Then we successfully get the .git Dump git repo on dev subdomain with git-dumper. git-dumper http://dev.linkvortex.htb/.git/ ./git-repo-dump Then we can found the admin certification ./git-repo-dump/ghost/core/test/regression/api/admin/authentication.test.js We have known the version of ghost v5.58.0 By searching this version, I found Ghost vulnerable to arbitrary file read via symlinks in content import CVE-2023-40028 Then we get the certification and we can use ssh to connect it. 2, shell as root We can just read the script rwxr--r-- 1 root root 745 Nov 1 08:46 /opt/ghost/clean_symlink.sh This Bash script is designed to check if an incoming link (possibly a s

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

ffuf, file, git

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** PORT   STATE SERVICE VERSION
22/tcp open  ssh     OpenSSH 8.9p1 Ubuntu 3ubuntu0.10 (Ubuntu Linux; protocol 2.0)
| ssh-hostkey: 
|   256 3e:f8:b9:68:c8:eb:57:0f:cb:0b:47:b9:86:50:83:eb (ECDSA)
|_  256 a2:ea:6e:e1:b6:d7:e7:c5:86:69:ce:ba:05:9e:38:13 (ED25519)
80/tcp open  http    Apache httpd
|_http-title: Did not follow redirect to http://linkvortex.htb/
|_http-server-header: Apache
Service Info: OS: Linux; CPE: cpe:/o:linux:linux_kernel

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
favicon.ico             [Status: 200, Size: 15406, Words: 43, Lines: 2, Duration: 104ms]
LICENSE                 [Status: 200, Size: 1065, Words: 149, Lines: 23, Duration: 46ms]
robots.txt              [Status: 200, Size: 121, Words: 7, Lines: 7, Duration: 39ms]
server-status           [Status: 403, Size: 199, Words: 14, Lines: 8, Duration: 15ms]
sitemap.xml             [Status: 200, Size: 527, Words: 6, Lines: 1, Duration: 36ms]

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
User-agent: *
Sitemap: http://linkvortex.htb/sitemap.xml
Disallow: /ghost/
Disallow: /p/
Disallow: /email/
Disallow: /r/

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

Documented artifact:
Copyright (c) 2013-2022 Ghost Foundation

Permission is hereby granted, free of charge, to any person
obtaining a copy of this software and associated documentation
files (the "Software"), to deal in the Software without
restriction, including without limitation the rights to use,
copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the
Software is furnished to do so, subject to the following
conditions:

The above copyright notice and this permission notice shall be
included in all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND,
EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES
OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND
NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT
HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY,
WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING
FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR
OTHER DEALINGS IN THE SOFTWARE.

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

**Expected:** dev                     [Status: 200, Size: 2538, Words: 670, Lines: 116, Duration: 26ms]

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

**Expected:** .hta                    [Status: 403, Size: 199, Words: 14, Lines: 8, Duration: 13ms]
.htpasswd               [Status: 403, Size: 199, Words: 14, Lines: 8, Duration: 14ms]
                        [Status: 200, Size: 2538, Words: 670, Lines: 116, Duration: 14ms]
.git/HEAD               [Status: 200, Size: 41, Words: 1, Lines: 2, Duration: 21ms]
.htaccess               [Status: 403, Size: 199, Words: 14, Lines: 8, Duration: 21ms]
cgi-bin/                [Status: 403, Size: 199, Words: 14, Lines: 8, Duration: 13ms]
index.html              [Status: 200, Size: 2538, Words: 670, Lines: 116, Duration: 13ms]
server-status           [Status: 403, Size: 199, Words: 14, Lines: 8, Duration: 19ms]

## Source

- Repository: `jesusgavancho/ctf11`
- Path: `Hackthebox/Soluciones/Machines/Easy/LinkVortex/Walkthrough.md`
- Commit: `01e0979f6ff8b9a2c2e1c1184691caa743fb06ba`
- URL: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Machines/Easy/LinkVortex/Walkthrough.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
