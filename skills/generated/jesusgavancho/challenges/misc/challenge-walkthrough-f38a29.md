---
id: challenge-walkthrough-f38a29
name: Walkthrough (273933)
description: 1,Recon Page check The index page seems like nothing here. In this place, there is uploading page here. In this place, only image files could be upload, and I can bypass the filter by adding a null byte after our aspx so that the app thinks it’s a jpg, but then saves it as an aspx: Then I upload it successfully, but it seems not work here. when I then view http://{target_ip}/UploadedFiles/cmdasp.aspx, it returns an error: It leads me to the web.config https://soroush.me/blog/tag/unrestricted-file-upload/ This blog has given us a way to use web.config with shell code. I would like use Nishang’s
category: misc
triggers: [walkthrough, encoding, ctf 11]
tools: [gobuster, file, radare2]
artifacts: [.ini, .txt]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-ctf11-b2c02df258c0
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Walkthrough

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-ctf11-b2c02df258c0.json` (`TECH-645165F8D8E83E32`)
**Source validation:** `imported`

## When to use

- Walkthrough
- encoding
- CTF 11

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** PORT STATE SERVICE VERSION 80/tcp open http Microsoft IIS httpd 7.5 |_http-server-header: Microsoft-IIS/7.5 | http-methods: |_ Potentially risky methods: TRACE |_http-title: Bounty Service Info: OS: Windows; CPE: cpe:/o:microsoft:windows

### 2. Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** root@kali# gobuster -u http://{target_ip} -w usr/share/wordlists/dirbuster/directory-list-2.3-medium.txt -t 30 -o gobuster_root -x aspx Gobuster v1.4.1 OJ Reeves (@TheColonial) ===================================================== ===================================================== [+] Mode : dir [+] Url/Domain : http://{target_ip}/ [+] Threads : 30 [+] Wordlist : /usr/share/wordlists/dirbuster/directory-list-2.3-medium.txt [+] Output file : gobuster_root [+] Status codes : 301,302,307,200,204

### 3. Documented command 3

Run the documented command 3 and inspect its output.

**Expected:** HTTP/1.1 200 OK Content-Type: text/html Last-Modified: Thu, 31 May 2018 03:46:26 GMT Accept-Ranges: bytes ETag: "20ba8ef391f8d31:0" Server: Microsoft-IIS/7.5 X-Powered-By: ASP.NET Date: Mon, 18 Jun 2018 13:39:22 GMT Connection: close Content-Length: 630

### 4. Documented command 4

Run the documented command 4 and inspect its output. Documented artifact:

### 5. Documented command 5

Run the documented command 5 and inspect its output. Documented artifact: PS C:\users\merlin\desktop> gci -force Directory: C:\users\merlin\desktop Mode LastWriteTime Length Name ---- ------------- ------ ---- -a-hs 5/30/2018 12:22 AM 282 desktop.ini -a-h- 5/30/2018 11:32 PM 32 user.txt

### 6. Documented command 6

Run the documented command 6 and inspect its output.

**Expected:** PS C:\Users\merlin\Desktop> systeminfo Host Name: BOUNTY OS Name: Microsoft Windows Server 2008 R2 Datacenter OS Version: 6.1.7600 N/A Build 7600 OS Manufacturer: Microsoft Corporation OS Configuration: Standalone Server OS Build Type: Multiprocessor Free Registered Owner: Windows User Registered Organization: Product ID: 55041-402-3606965-84760 Original Install Date: 5/30/2018, 12:22:24 AM System Boot Time: 12/16/2024, 3:19:53 AM System Manufacturer: VMware, Inc. System Model: VMware Virtual Pl

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
