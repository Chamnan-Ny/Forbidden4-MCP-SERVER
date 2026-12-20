---
id: challenge-walkthrough-46aaff
name: Walkthrough (182059)
description: 1, Recon Page check Then we can successfully get the login page from this sub-domain here. Then we continue to check the /status, then we continue to enumerate the web-contents, we can get one target here. /status/temp http://status.whiterabbit.htb/status/ http://status.whiterabbit.htb/status/temp Let's add these sub-domains into /etc/hostsand check what happened to them http://ddb09a8558c9.whiterabbit.htb/login?next=%2F http://a668910b5514e.whiterabbit.htb/ Then we can get these new services, firstly we don't have any credits here, so I would start with the wiki page. http://a668910b5514e.whi
category: misc
triggers: [walkthrough, encoding, ctf 11]
tools: [ffuf, dirb, sqlmap, file, hashcat, hydra, ida]
artifacts: [.txt]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: jesusgavancho-ctf11-aa7799766c9b
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
optional_tools: [ghidra]
---
# Walkthrough

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-ctf11-aa7799766c9b.json` (`TECH-BFF7329069BD661A`)
**Source validation:** `imported`

## When to use

- Walkthrough
- encoding
- CTF 11

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** PORT STATE SERVICE VERSION 22/tcp open ssh OpenSSH 9.6p1 Ubuntu 3ubuntu13.9 (Ubuntu Linux; protocol 2.0) | ssh-hostkey: | 256 0f:b0:5e:9f:85:81:c6:ce:fa:f4:97:c2:99:c5:db:b3 (ECDSA) |_ 256 a9:19:c3:55:fe:6a:9a:1b:83:8f:9d:21:0a:08:95:47 (ED25519) 80/tcp open http Caddy httpd |_http-server-header: Caddy |_http-title: Did not follow redirect to http://whiterabbit.htb 2222/tcp open ssh OpenSSH 9.6p1 Ubuntu 3ubuntu13.5 (Ubuntu Linux; protocol 2.0) | ssh-hostkey: | 256 c8:28:4c:7a:6f:25:7b:58:76:65:d

### 2. Documented command 2

Run the documented command 2 and inspect its output.

```bash
ffuf -u http://whiterabbit.htb/FUZZ -w /usr/share/wordlists/dirb/common.txt

        /'___\  /'___\           /'___\
       /\ \__/ /\ \__/  __  __  /\ \__/
       \ \ ,__\\ \ ,__\/\ \/\ \ \ \ ,__\
        \ \ \_/ \ \ \_/\ \ \_\ \ \ \ \_/
         \ \_\   \ \_\  \ \____/  \ \_\
          \/_/    \/_/   \/___/    \/_/

       v2.1.0-dev
________________________________________________

 :: Method           : GET
 :: URL              : http://whiterabbit.htb/FUZZ
 :: Wordlist         : FUZZ: /usr/share/wordlists/dirb/common.txt
 :: Follow redirects : false
 :: Calibration      : false
 :: Timeout          : 10
 :: Threads          : 40
 :: Matcher          : Response status: 200-299,301,302,307,401,403,405,500
________________________________________________

                        [Status: 200, Size: 6109, Words: 1815, Lines: 117, Duration: 59ms]
index.html              [Status: 200, Size: 6109, Words: 1815, Lines: 117, Duration: 8ms]
:: Progress: [4614/4614] :: Job [1/1] :: 1834 req/sec :: Duration: [0:00:02] :: Errors: 0 ::
```

### 3. Documented command 3

Run the documented command 3 and inspect its output.

```bash
ffuf -u http://whiterabbit.htb/ -w /usr/share/wordlists/SecLists/Discovery/DNS/subdomains-top1million-110000.txt -H "Host:FUZZ.whiterabbit.htb" -fs 0

Then we successfully get he valid sub-domain here.
status                  [Status: 302, Size: 32, Words: 4, Lines: 1, Duration: 20ms]
```

### 4. Documented command 4

Run the documented command 4 and inspect its output.

**Expected:** whatweb http://status.whiterabbit.htb/dashboard http://status.whiterabbit.htb/dashboard [200 OK] Country[RESERVED][ZZ], HTML5, HTTPServer[Caddy], IP[{target_ip}], Script[module], Title[Uptime Kuma], X-Frame-Options[SAMEORIGIN]

### 5. Documented command 5

Run the documented command 5 and inspect its output. Documented artifact: assets [Status: 301, Size: 179, Words: 7, Lines: 11, Duration: 52ms] favicon.ico [Status: 200, Size: 15086, Words: 14, Lines: 4, Duration: 21ms] robots.txt [Status: 200, Size: 25, Words: 3, Lines: 2, Duration: 44ms] screenshots [Status: 301, Size: 189, Words: 7, Lines: 11, Duration: 40ms] upload [Status: 301, Size: 179, Words: 7, Lines: 11, Duration: 36ms] status[Status: 200, Size: 0, Words: 7, Lines: 11, Duration: 36ms]

### 6. Documented command 6

Run the documented command 6 and inspect its output. Documented artifact: Of course! Here's the key point summary in English, suitable for reports, executive briefs, or presentations: --- ### **Key Summary: Integrating Gophish with n8n for Automated Phishing Simulation Analysis** #### ✅ **Background** - **Gophish** is an open-source phishing simulation toolkit used to test and improve user awareness of phishing attacks. - **n8n** is a workflow automation tool that can process incoming data from Gophish in real time, helping automate the tracking and scoring of user responses. --- #### 🔗 **Core Integration Steps** 1. **Webhook Reception** - An n8n webhook node receives POST requests from Gophish. - Each request includes key event data: campaign ID, recipient email, and action type (e.g., link clicked). 2. **Security: Signature Verification** - Gophish adds an `x-gophish-signature` header using HMAC (Hash-based Message Authentication Code). - n8n verifies this signature using a shared se

## Placeholders to review

`FUZZ`, `GET`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
