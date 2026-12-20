---
id: challenge-jurassic-park-19238e
name: Jurassic Park
description: Initial nmap -p- revealed: nikto and dirb against the website revealed a delete page, whose contents was the following: The assets dir was also listable. It contained images and a few audio files, none of which seemed to contain anything of note. Clicking through the website to shop.php there were three packages you could buy. Clicking through on any of them took me to item.php with a query param id of 1, 2 or 3. The id seemed injectable; some entries, like id=* would return a mysql error. Others, like id=', would trigger a denied error page with a jurassic park themed error. sqlmap didnt work
category: web
triggers: [jurassic park, sql_injection, tryhackme, jurassic, park]
tools: [nmap, dirb, nikto, sqlmap, file]
artifacts: [.txt]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: chrispritchard-ctf-writeups-1f4b0b894e2d
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Jurassic Park

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `chrispritchard-ctf-writeups-1f4b0b894e2d.json` (`TECH-A0321B96DF39BDE4`)
**Source validation:** `imported`

## When to use

- Jurassic Park
- sql_injection
- TryHackMe

## Steps

### 1. Recon

Initial nmap -p- revealed: nikto and dirb against the website revealed a delete page, whose contents was the following: The assets dir was also listable. It contained images and a few audio files, none of which seemed to contain anything of note. Clicking through the website to shop.php there were three packages you could buy. Clicking through on any of them took me to item.php with a query param id of 1, 2 or 3. The id seemed injectable; some entries, like id=* would return a mysql error. Other

**Expected:** Starting Nmap 7.80 ( https://nmap.org ) at 2020-04-26 02:54 UTC Nmap scan report for ip-10-10-23-246.eu-west-1.compute.internal ({target_ip}) Host is up (0.00065s latency). Not shown: 65533 closed ports PORT STATE SERVICE 22/tcp open ssh 80/tcp open http MAC Address: 02:C7:70:B4:4A:54 (Unknown) Nmap done: 1 IP address (1 host up) scanned in 2.83 seconds ... New priv esc for Ubunut?? Change MySQL password on main system! ... Dennis, why have you blocked these characters: ' # DROP - username @ ---

### 2. Flags

flag1.txt was in dennis's home dir: b89f2d69c56b9981ac92dd267f I ran sudo -l immediately, and discovered: dennis had a test.sh file saying flag5.txt was under /root. I used sudo scp /root/flag5.txt . to get flag5 where I could read it: <REDACTED_HASH> find / -name flag* 2>/dev/null revealed flag2 at /boot/grub/fonts/flagTwo.txt: <REDACTED_HASH> (I could also have found this path via checking some of dennis' history files). flag3 was the top entry of dennis' .bas Documented artifact: Matching Defaults entries for dennis on ip-10-10-23-246.eu-west-1.compute.internal: env_reset, mail_badpass, secure_path=/usr/local/sbin\:/usr/local/bin\:/usr/sbin\:/usr/bin\:/sbin\:/bin\:/snap/bin User dennis may run the following commands on ip-10-10-23-246.eu-west-1.compute.internal: (ALL) NOPASSWD: /usr/bin/scp

**Expected:** revealed flag2 at /boot/grub/fonts/flagTwo.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
