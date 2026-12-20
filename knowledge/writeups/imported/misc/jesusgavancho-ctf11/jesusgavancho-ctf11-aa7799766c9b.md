# Walkthrough

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BFF7329069BD661A`
> Repository: jesusgavancho/ctf11
> Original path: Hackthebox/Soluciones/Machines/Insane/WhiteRabbit/Walkthrough.md
> Source: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Machines/Insane/WhiteRabbit/Walkthrough.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** CTF 11
**Difficulty:** 

## Description

1, Recon Page check Then we can successfully get the login page from this sub-domain here. Then we continue to check the /status, then we continue to enumerate the web-contents, we can get one target here. /status/temp http://status.whiterabbit.htb/status/ http://status.whiterabbit.htb/status/temp Let's add these sub-domains into /etc/hostsand check what happened to them http://ddb09a8558c9.whiterabbit.htb/login?next=%2F http://a668910b5514e.whiterabbit.htb/ Then we can get these new services, firstly we don't have any credits here, so I would start with the wiki page. http://a668910b5514e.whiterabbit.htb/en/gophish_webhooks This page has explain http://ddb09a8558c9.whiterabbit.htb/ This page explains how the site works and the various implementation details. So we need to find the valid HMAC hash here Then we successfully get the secret here. 3CWVGMndgMvdVAzOjqBiTicmv7gxc6IS By checking

## Concept

1, Recon Page check Then we can successfully get the login page from this sub-domain here. Then we continue to check the /status, then we continue to enumerate the web-contents, we can get one target here. /status/temp http://status.whiterabbit.htb/status/ http://status.whiterabbit.htb/status/temp Let's add these sub-domains into /etc/hostsand check what happened to them http://ddb09a8558c9.whiterabbit.htb/login?next=%2F http://a668910b5514e.whiterabbit.htb/ Then we can get these new services, firstly we don't have any credits here, so I would start with the wiki page. http://a668910b5514e.whiterabbit.htb/en/gophish_webhooks This page has explain http://ddb09a8558c9.whiterabbit.htb/ This page explains how the site works and the various implementation details. So we need to find the valid HMAC hash here Then we successfully get the secret here. 3CWVGMndgMvdVAzOjqBiTicmv7gxc6IS By checking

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

ffuf, dirb, sqlmap, file, hashcat, hydra, ghidra, ida

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** PORT     STATE SERVICE VERSION
22/tcp   open  ssh     OpenSSH 9.6p1 Ubuntu 3ubuntu13.9 (Ubuntu Linux; protocol 2.0)
| ssh-hostkey: 
|   256 0f:b0:5e:9f:85:81:c6:ce:fa:f4:97:c2:99:c5:db:b3 (ECDSA)
|_  256 a9:19:c3:55:fe:6a:9a:1b:83:8f:9d:21:0a:08:95:47 (ED25519)
80/tcp   open  http    Caddy httpd
|_http-server-header: Caddy
|_http-title: Did not follow redirect to http://whiterabbit.htb
2222/tcp open  ssh     OpenSSH 9.6p1 Ubuntu 3ubuntu13.5 (Ubuntu Linux; protocol 2.0)
| ssh-hostkey: 
|   256 c8:28:4c:7a:6f:25:7b:58:76:65:d8:2e:d1:eb:4a:26 (ECDSA)
|_  256 ad:42:c0:28:77:dd:06:bd:19:62:d8:17:30:11:3c:87 (ED25519)
Service Info: OS: Linux; CPE: cpe:/o:linux:linux_kernel

### exploitation: Documented command 2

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

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```bash
ffuf -u http://whiterabbit.htb/ -w /usr/share/wordlists/SecLists/Discovery/DNS/subdomains-top1million-110000.txt -H "Host:FUZZ.whiterabbit.htb" -fs 0

Then we successfully get he valid sub-domain here.
status                  [Status: 302, Size: 32, Words: 4, Lines: 1, Duration: 20ms]
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

**Expected:** whatweb http://status.whiterabbit.htb/dashboard                          
http://status.whiterabbit.htb/dashboard [200 OK] Country[RESERVED][ZZ], HTML5, HTTPServer[Caddy], IP[{target_ip}], Script[module], Title[Uptime Kuma], X-Frame-Options[SAMEORIGIN]

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

Documented artifact:
assets                  [Status: 301, Size: 179, Words: 7, Lines: 11, Duration: 52ms]
favicon.ico             [Status: 200, Size: 15086, Words: 14, Lines: 4, Duration: 21ms]
robots.txt              [Status: 200, Size: 25, Words: 3, Lines: 2, Duration: 44ms]
screenshots             [Status: 301, Size: 189, Words: 7, Lines: 11, Duration: 40ms]
upload                  [Status: 301, Size: 179, Words: 7, Lines: 11, Duration: 36ms]
status[Status: 200, Size: 0, Words: 7, Lines: 11, Duration: 36ms]

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

Documented artifact:
Of course! Here's the key point summary in English, suitable for reports, executive briefs, or presentations:

---

### **Key Summary: Integrating Gophish with n8n for Automated Phishing Simulation Analysis**

#### ✅ **Background**
- **Gophish** is an open-source phishing simulation toolkit used to test and improve user awareness of phishing attacks.
- **n8n** is a workflow automation tool that can process incoming data from Gophish in real time, helping automate the tracking and scoring of user responses.

---

#### 🔗 **Core Integration Steps**

1. **Webhook Reception**
   - An n8n webhook node receives POST requests from Gophish.
   - Each request includes key event data: campaign ID, recipient email, and action type (e.g., link clicked).

2. **Security: Signature Verification**
   - Gophish adds an `x-gophish-signature` header using HMAC (Hash-based Message Authentication Code).
   - n8n verifies this signature using a shared secret key to ensure the data is authentic and untampered.
   - This protects against spoofed events and injection attacks (e.g., SQLi).

---

#### 🗃️ **Database Logic**

- **User Validation**: Confirms the user’s email exists in the internal database.
- **

## Source

- Repository: `jesusgavancho/ctf11`
- Path: `Hackthebox/Soluciones/Machines/Insane/WhiteRabbit/Walkthrough.md`
- Commit: `01e0979f6ff8b9a2c2e1c1184691caa743fb06ba`
- URL: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Machines/Insane/WhiteRabbit/Walkthrough.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
