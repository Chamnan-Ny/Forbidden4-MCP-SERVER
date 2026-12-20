# TryHackMe — Valley

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E85A8EDE3D109BD5`
> Repository: Aymwvn/CTF-Writeups
> Original path: web/thm_valley/README.md
> Source: https://github.com/Aymwvn/CTF-Writeups/blob/ab5c7caad986ebdfcc99c1677aea89f82f12d053/web/thm_valley/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** TryHackMe
**Difficulty:** medium

## Description

Standard boot2root flow: get a foothold on the box, find user.txt, escalate privileges. What made Valley interesting wasn't brute-forcing anything — it was following a trail of breadcrumbs: a dev's sloppy notes led to hardcoded JS credentials, which led to an FTP server, which led to packet captures, which led to real SSH credentials. Every step fed the next.

## Concept

Standard boot2root flow: get a foothold on the box, find user.txt, escalate privileges. What made Valley interesting wasn't brute-forcing anything — it was following a trail of breadcrumbs: a dev's sloppy notes led to hardcoded JS credentials, which led to an FTP server, which led to packet captures, which led to real SSH credentials. Every step fed the next.

## Objective

Standard boot2root flow: get a foothold on the box, find user.txt, escalate privileges. What made Valley interesting wasn't brute-forcing anything — it was following a trail of breadcrumbs: a dev's sloppy notes led to hardcoded JS credentials, which led to an FTP server, which led to packet captures, which led to real SSH credentials. Every step fed the next.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 8/8 snippets parsed; none executed.

## Indicators

- Web Enumeration · Information Disclosure Analysis · Client-Side Code Review · FTP Exploitation · Network Traffic Analysis (Wireshark) · Credential Hunting · Hash Cracking · Cron Jo

## Tools

nmap, gobuster, dirb, python, strings, file, wireshark

## Phases

### recon: 1️⃣ Reconnaissance

Started with a full port sweep to make sure nothing was hiding on a non-standard port, then a targeted service/version scan on what came back. Result: Reasoning: Only two services, both common and patched versions. Neither OpenSSH 8.2p1 nor Apache 2.4.41 has a known unauthenticated RCE — a quick searchsploit check on both confirmed nothing usable. This told me immediately: the vulnerability lives in the web application itself, not the underlying services. Attack surface = port 80.

```bash
nmap -sV -T4 -Pn {target_ip}
```

**Expected:** PORT   STATE SERVICE VERSION
22/tcp open  ssh     OpenSSH 8.2p1 Ubuntu 4ubuntu0.5 (Ubuntu Linux; protocol 2.0)
80/tcp open  http    Apache httpd 2.4.41 ((Ubuntu))

### enumeration: 3️⃣ Directory Enumeration — Round 1

Result: (.htaccess / .htpasswd variants all returned expected 403 — Apache's default protection, not useful here.) gallery and pricing matched the site's own navigation — expected, low priority. static/ stood out — generic name, worth digging into since static asset directories often get overlooked by whoever configured directory listing permissions.

```bash
gobuster dir -u http://{target_ip} -w /usr/share/wordlists/dirb/common.txt -x php,html,txt,bak
```

**Expected:** gallery      (Status: 301) → /gallery/
index.html   (Status: 200)
pricing      (Status: 301) → /pricing/
static       (Status: 301) → /static/

### enumeration: 4️⃣ Directory Enumeration — Round 2 (the actual lead)

Result (partial): Reasoning: These aren't real English wordlist matches — they're numeric names, meaning they were only found because common.txt happens to include short numeric strings. The tiny file size on 00 (127 bytes) compared to the others (600KB+, clearly images) immediately flagged it as text content worth reading directly rather than a photo.

```bash
gobuster dir -u http://{target_ip}/static/ -w /usr/share/wordlists/dirb/common.txt
```

**Expected:** 00   (Status: 200) [Size: 127]
11   (Status: 200) [Size: 627909]
3    (Status: 200) [Size: 421858]

### analysis: 5️⃣ The Dev Notes Leak

Visiting http://{target_ip}/static/00 directly revealed a plaintext note, clearly left behind by a developer and never cleaned up: This is the single most important find in the whole box. A throwaway internal note directly disclosed a hidden path (/dev1243224123123) that was never linked anywhere on the site and would never have shown up in a generic wordlist scan. This is a textbook example of information disclosure through developer carelessness — exactly the kind of finding I'd flag in a r

Documented artifact:
dev notes from valleyDev:
-add wedding photo examples
-redo the editing on #4
-remove /dev1243224123123
-check for SIEM alerts

**Expected:** revealed a plaintext note, clearly left behind by a developer and never cleaned up: This is the single most important find in the whole box.

### analysis: 7️⃣ Client-Side Logic Flaw — Hardcoded Credentials

Reading dev.js in the browser's source view exposed the entire authentication logic running client-side, including this: This is a critical, classic vulnerability: authentication logic that should live server-side was implemented entirely in client-side JavaScript, with the credentials hardcoded in plaintext. Anyone who reads the page source gets the login instantly — no exploitation skill required beyond knowing to check view-source:. Using siemDev / california in the login form redirected to d

```javascript
loginButton.addEventListener("click", (e) => {
    e.preventDefault();
    const username = loginForm.username.value;
    const password = ;

    if (username === "sie****" && password === "cal*****") {
        window.location.href = "/dev1243224123123/devNotes37370.txt";
    } else {
        loginErrorMsg.style.opacity = 1;
    }
});
```

### analysis: 8️⃣ FTP — Picking Up the Trail

Once inside, listing the directory revealed three packet capture files: Reasoning: The dev note earlier said *"check for SIEM alerts"* — these filenames (siemFTP, siemHTTP1/2) directly matched that hint. Pulled all three down locally with mget for offline analysis.

```bash
ftp {target_ip} 37370
Name: siemDev
Password: 
230 Login successful.
```

**Expected:** -rw-rw-r--   1 1000  1000     7272 Mar 06 2023 siemFTP.pcapng
-rw-rw-r--   1 1000  1000  1978716 Mar 06 2023 siemHTTP1.pcapng
-rw-rw-r--   1 1000  1000  1972448 Mar 06 2023 siemHTTP2.pcapng

### analysis: 9️⃣ Network Forensics — Wireshark

Opened each capture in Wireshark, filtered on http to skip irrelevant background noise (OCSP cert-check traffic, etc.) and focus on actual application traffic. Inside siemHTTP2.pcapng, one packet stood out: a POST /index.html request with form-encoded data. Wireshark's protocol dissector broke it down cleanly: This is exactly why the pcap files existed — someone had logged into the site at some point while the traffic was being captured (deliberately, for "SIEM monitoring"), and the login was se

Documented artifact:
Form item: "uname" = "valleyDev"
Form item: "psw"   = "ph0******"
Form item: "remember" = "on"

### exploitation: 🔟 Foothold — SSH as valleyDev

Logged in successfully. Confirmed access with ls -la: ✅ User flag obtained.

```bash
ssh valleyDev@{target_ip}
Password:
```

**Expected:** -rw-rw-rw-  1 root  root  24 Mar 13 2023 user.txt

### exploitation: 🔟 Foothold — SSH as valleyDev (command 2)

Logged in successfully. Confirmed access with ls -la: ✅ User flag obtained.

```bash
cat user.txt
```

**Expected:** -rw-rw-rw-  1 root  root  24 Mar 13 2023 user.txt

### privilege_escalation: 1️⃣1️⃣ Privilege Escalation — Hash Discovery

While enumerating further on the box, came across garbled/binary-adjacent output containing a login banner fragment (*"Welcome to Valley Inc. Authentica[tion]..."*) alongside an isolated MD5 hash: Rather than trying to crack this locally with a limited wordlist (time-consuming and not guaranteed), used CrackStation — a free rainbow-table-backed hash lookup covering MD5/NTLM/SHA family hashes — since MD5 with no visible salt is exactly the profile it's built for. Result:

**Expected:** e6722920bab2326f8217e4
...
Hash: e67*********
Type: MD5
Result: l*****

### lateral_movement: 1️⃣2️⃣ Lateral Movement — SSH as valley

✅ Second foothold confirmed — moved from valleyDev to the valley user using the cracked credential.

```bash
ssh valley@{target_ip}
Password:
```

### privilege_escalation: 1️⃣3️⃣ Privilege Escalation — Enumerating Scheduled Tasks

With a foothold as valley, the next standard check was what's running as root that a low-priv user can influence. Cron jobs are one of the highest-value targets for this, since anything root schedules runs with root's permissions regardless of who set it up. The last line is the finding. A custom Python script, photosEncrypt.py, runs every single minute, as root — a highly unusual cadence for a "business" cron job, and a huge red flag: any bug in that script executes with full root privileges, o

```bash
cat /etc/crontab
```

**Expected:** 17 *    * * *   root    cd / && run-parts --report /etc/cron.hourly
1  *    * * *   root    python3 /photos/script/photosEncrypt.py

## Lessons Learned

- Always check view-source: before brute-forcing a login form. Client-side auth logic is a real vulnerability class, not just a CTF trope — I've seen sloppier versions of this in actual web pentests.
- Leftover dev notes and comments are free reconnaissance. The /static/00 file alone unlocked half the box. In a real engagement, this is exactly the kind of finding that goes straight into a findings register.
- Packet captures are a legitimate credential-hunting target, not just a "Wireshark 101" exercise — cleartext HTTP logins caught on the wire are a direct path to compromise.
- MD5 hashes without a salt are effectively already broken — don't waste time brute-forcing locally when a service like CrackStation exists for common/weak passwords.
- Chain every finding. Nothing here was a single silver-bullet exploit — it was five small, individually "minor" findings chained together into full compromise. This mirrors real-world engagements more than a single flashy CVE would.

## Source

- Repository: `Aymwvn/CTF-Writeups`
- Path: `web/thm_valley/README.md`
- Commit: `ab5c7caad986ebdfcc99c1677aea89f82f12d053`
- URL: https://github.com/Aymwvn/CTF-Writeups/blob/ab5c7caad986ebdfcc99c1677aea89f82f12d053/web/thm_valley/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
