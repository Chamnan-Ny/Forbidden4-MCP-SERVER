# Jurassic Park

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A0321B96DF39BDE4`
> Repository: ChrisPritchard/ctf-writeups
> Original path: tryhackme-rooms/jurassicpark.md
> Source: https://github.com/ChrisPritchard/ctf-writeups/blob/44f7d6b618d32e84c253de469c92d5eaefad8602/tryhackme-rooms/jurassicpark.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** TryHackMe
**Difficulty:** 

## Description

Initial nmap -p- revealed: nikto and dirb against the website revealed a delete page, whose contents was the following: The assets dir was also listable. It contained images and a few audio files, none of which seemed to contain anything of note. Clicking through the website to shop.php there were three packages you could buy. Clicking through on any of them took me to item.php with a query param id of 1, 2 or 3. The id seemed injectable; some entries, like id=* would return a mysql error. Others, like id=', would trigger a denied error page with a jurassic park themed error. sqlmap didnt work - kept timing out (later when I examined the source of the page, there seems to be some anti-sqlmap

## Concept

Initial nmap -p- revealed: nikto and dirb against the website revealed a delete page, whose contents was the following: The assets dir was also listable. It contained images and a few audio files, none of which seemed to contain anything of note. Clicking through the website to shop.php there were three packages you could buy. Clicking through on any of them took me to item.php with a query param id of 1, 2 or 3. The id seemed injectable; some entries, like id=* would return a mysql error. Others, like id=', would trigger a denied error page with a jurassic park themed error. sqlmap didnt work - kept timing out (later when I examined the source of the page, there seems to be some anti-sqlmap

## Objective

Reproduce the documented solution for Jurassic Park and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Recon
- Flags

## Tools

nmap, dirb, nikto, sqlmap, file

## Phases

### recon: Recon

Initial nmap -p- revealed: nikto and dirb against the website revealed a delete page, whose contents was the following: The assets dir was also listable. It contained images and a few audio files, none of which seemed to contain anything of note. Clicking through the website to shop.php there were three packages you could buy. Clicking through on any of them took me to item.php with a query param id of 1, 2 or 3. The id seemed injectable; some entries, like id=* would return a mysql error. Other

**Expected:** Starting Nmap 7.80 ( https://nmap.org ) at 2020-04-26 02:54 UTC
Nmap scan report for ip-10-10-23-246.eu-west-1.compute.internal ({target_ip})
Host is up (0.00065s latency).
Not shown: 65533 closed ports
PORT   STATE SERVICE
22/tcp open  ssh
80/tcp open  http
MAC Address: 02:C7:70:B4:4A:54 (Unknown)

Nmap done: 1 IP address (1 host up) scanned in 2.83 seconds
...
New priv esc for Ubunut??

Change MySQL password on main system!
...
Dennis, why have you blocked these characters: ' # DROP - username @ ---- Is this our WAF now?

### flag_recovery: Flags

flag1.txt was in dennis's home dir: b89f2d69c56b9981ac92dd267f I ran sudo -l immediately, and discovered: dennis had a test.sh file saying flag5.txt was under /root. I used sudo scp /root/flag5.txt . to get flag5 where I could read it: <REDACTED_HASH> find / -name flag* 2>/dev/null revealed flag2 at /boot/grub/fonts/flagTwo.txt: <REDACTED_HASH> (I could also have found this path via checking some of dennis' history files). flag3 was the top entry of dennis' .bas

Documented artifact:
Matching Defaults entries for dennis on ip-10-10-23-246.eu-west-1.compute.internal:
    env_reset, mail_badpass, secure_path=/usr/local/sbin\:/usr/local/bin\:/usr/sbin\:/usr/bin\:/sbin\:/bin\:/snap/bin

User dennis may run the following commands on ip-10-10-23-246.eu-west-1.compute.internal:
    (ALL) NOPASSWD: /usr/bin/scp

**Expected:** revealed flag2 at /boot/grub/fonts/flagTwo.

## Source

- Repository: `ChrisPritchard/ctf-writeups`
- Path: `tryhackme-rooms/jurassicpark.md`
- Commit: `44f7d6b618d32e84c253de469c92d5eaefad8602`
- URL: https://github.com/ChrisPritchard/ctf-writeups/blob/44f7d6b618d32e84c253de469c92d5eaefad8602/tryhackme-rooms/jurassicpark.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
