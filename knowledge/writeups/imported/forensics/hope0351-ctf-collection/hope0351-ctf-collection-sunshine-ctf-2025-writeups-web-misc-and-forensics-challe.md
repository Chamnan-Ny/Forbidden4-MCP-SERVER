# Sunshine CTF 2025 Writeups - Web, Misc and Forensics Challenges

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3D46C35836179C22`
> Repository: Hope0351/CTF-collection
> Original path: 05-forensics/writeups/medium/sunshine-ctf-2025-writeups-web-misc-and-forensics-challenges-6339e6d7b72b.md
> Source: https://github.com/Hope0351/CTF-collection/blob/e11efb67c3cc20678541ccef948f8fdc52ea764d/05-forensics/writeups/medium/sunshine-ctf-2025-writeups-web-misc-and-forensics-challenges-6339e6d7b72b.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

I visited https://comet.sunshinectf.games and saw the landing page saying “no robots are allowed” and the Robot Protocol note warning that “automated agents are forbidden”. This immediately makes me think there might be endpoints that the site is trying to hide it from bots. So I checked /robots.txt. robots.txt is a standard file that websites use to tell search engines and other crawlers which paths they shouldn’t index or visit. The file contained Disallow: /admin, so I navigated to /admin in the browser. Viewing the page source revealed the whole problem in plain sight: two Base64 strings decoded with atob(...) and assigned to real_username and real_passwd in client JavaScript. The login

## Concept

Reproduce the documented solution for Sunshine CTF 2025 Writeups - Web, Misc and Forensics Challenges and recover the flag.

## Objective

Reproduce the documented solution for Sunshine CTF 2025 Writeups - Web, Misc and Forensics Challenges and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 4/4 snippets parsed; none executed.

## Indicators

- Lunar Auth (Web)
- Lunar File Invasion (Web)
- Lunar File Invasion (Web) (command 2)
- Web Forge (Web)

## Tools

ffuf, strings, file

## Phases

### analysis: Lunar Auth (Web)

I visited https://comet.sunshinectf.games and saw the landing page saying “no robots are allowed” and the Robot Protocol note warning that “automated agents are forbidden”. This immediately makes me think there might be endpoints that the site is trying to hide it from bots. So I checked /robots.txt. robots.txt is a standard file that websites use to tell search engines and other crawlers which paths they shouldn’t index or visit. The file contained Disallow: /admin, so I navigated to /admin in

```bash
echo -n "YWxpbXVoYW1tYWRzZWN1cmVk" | base64 -d
echo -n "UzNjdXI0X1BAJCR3MFJEIQ==" | base64 -d
```

**Expected:** revealed the whole problem in plain sight: two Base64 strings decoded with atob(.

### analysis: Lunar File Invasion (Web)

I visited https://asteroid.sunshinectf.games and the index shows a simple “Health Check” page with an image and a status (Status: UP). Nothing interesting on the surface. I immediately checked robots.txt and found sensitive files. Requesting /.gitignore_test returned a plain text file which clearly looked like a dev .gitignore helper file. It told static files are stored in /index/static/ such as login.html~. That told me to check /index/static/login.html~. /index/static/login.html~ returned a H

Documented artifact:
const viewUrl = `/admin/download/${filename}`;
fetch(viewUrl)
.then(response => response.text())

**Expected:** shows a simple “Health Check” page with an image and a status (Status: UP).

### analysis: Lunar File Invasion (Web) (command 2)

I visited https://asteroid.sunshinectf.games and the index shows a simple “Health Check” page with an image and a status (Status: UP). Nothing interesting on the surface. I immediately checked robots.txt and found sensitive files. Requesting /.gitignore_test returned a plain text file which clearly looked like a dev .gitignore helper file. It told static files are stored in /index/static/ such as login.html~. That told me to check /index/static/login.html~. /index/static/login.html~ returned a H

```bash
ffuf -w /usr/share/seclists/Fuzzing/LFI/LFI-Jhaddix.txt \
-u '' \
-H 'Cookie: session=' \
-t 1 -fs 305 -p 2.0
```

**Expected:** shows a simple “Health Check” page with an image and a status (Status: UP).

### analysis: Web Forge (Web)

Visiting the root of the site shows a small webapp called Space Forge with a link to an SSRF tool at /fetch. Accessing /fetch directly returned a 403 with the message: 403 Forbidden: missing or incorrect SSRF access header. Then I checked robots.txt and it leaks useful hints. That comment suggested the /fetch endpoint expects a specific header with a true value. I created a header wordlist using ChatGPT and used ffuf to fuzz possible header names. ffuf returned two hits for Allow (uppercase) and

```bash
ffuf -w headers.txt -u '' -H 'FUZZ: true' -fc 403
```

**Expected:** {{request|attr('application')|attr('\\x5f\\x5fglobals\\x5f\\x5f')|attr('\\x5f\\x5fgetitem\\x5f\\x5f')('\\x5f\\x5fbuiltins\\x5f\\x5f')|attr('\\x5f\\x5fgetitem\\x5f\\x5f')('\\x5f\\x5fimport\\x5f\\x5f')('os')|attr('popen')('id')|attr('read')()}}

### analysis: Web Forge (Web) (command 2)

Visiting the root of the site shows a small webapp called Space Forge with a link to an SSRF tool at /fetch. Accessing /fetch directly returned a 403 with the message: 403 Forbidden: missing or incorrect SSRF access header. Then I checked robots.txt and it leaks useful hints. That comment suggested the /fetch endpoint expects a specific header with a true value. I created a header wordlist using ChatGPT and used ffuf to fuzz possible header names. ffuf returned two hits for Allow (uppercase) and

```bash
echo Y2F0IGZsYWcudHh0 | base64 -d | bash
```

**Expected:** {{request|attr('application')|attr('\\x5f\\x5fglobals\\x5f\\x5f')|attr('\\x5f\\x5fgetitem\\x5f\\x5f')('\\x5f\\x5fbuiltins\\x5f\\x5f')|attr('\\x5f\\x5fgetitem\\x5f\\x5f')('\\x5f\\x5fimport\\x5f\\x5f')('os')|attr('popen')('id')|attr('read')()}}

## Source

- Repository: `Hope0351/CTF-collection`
- Path: `05-forensics/writeups/medium/sunshine-ctf-2025-writeups-web-misc-and-forensics-challenges-6339e6d7b72b.md`
- Commit: `e11efb67c3cc20678541ccef948f8fdc52ea764d`
- URL: https://github.com/Hope0351/CTF-collection/blob/e11efb67c3cc20678541ccef948f8fdc52ea764d/05-forensics/writeups/medium/sunshine-ctf-2025-writeups-web-misc-and-forensics-challenges-6339e6d7b72b.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
