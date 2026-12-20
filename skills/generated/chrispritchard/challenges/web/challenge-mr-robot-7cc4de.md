---
id: challenge-mr-robot-7cc4de
name: Mr. Robot
description: nmap -p {target_ip} reveals: Both website addresses loaded a sort of qausi-terminal in the browser, something that looks like it was maybe copied from a promotional site for the show. Nikto on the http site revealed: robots.txt contained: Giving me an easy first key of 073403c8a58a1f80d943455fb30724b9 fsocity.dic (note the mispelled society) seemed to be a show-focused wordlist. Hmm...
category: web
triggers: [mr. robot, xss, tryhackme, mr., robot]
tools: [nmap, nikto, netcat, python, strings, file, hydra]
artifacts: [.txt]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: chrispritchard-ctf-writeups-beb83cb0ee30
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Mr. Robot

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `chrispritchard-ctf-writeups-beb83cb0ee30.json` (`TECH-B05B570755ACCC4F`)
**Source validation:** `imported`

## When to use

- Mr. Robot
- xss
- TryHackMe

## Steps

### 1. Recon

nmap -p {target_ip} reveals: Both website addresses loaded a sort of qausi-terminal in the browser, something that looks like it was maybe copied from a promotional site for the show. Nikto on the http site revealed: robots.txt contained: Giving me an easy first key of 073403c8a58a1f80d943455fb30724b9 fsocity.dic (note the mispelled society) seemed to be a show-focused wordlist. Hmm... Documented artifact: - Nikto v2.1.6 --------------------------------------------------------------------------- + Target IP: {target_ip} + Target Hostname: {target_ip} + Target Port: 80 + Start Time: 2020-04-30 04:30:32 (GMT0) --------------------------------------------------------------------------- + Server: Apache + The X-XSS-Protection header is not defined. This header can hint to the user agent to protect against some forms of XSS + The X-Content-Type-Options header is not set. This could allow the user agent to render the content of the site in a different fashion to the MIME type + Retrieved x-p

**Expected:** Starting Nmap 7.80 ( https://nmap.org ) at 2020-04-30 04:22 UTC Nmap scan report for ip-10-10-156-16.eu-west-1.compute.internal ({target_ip}) Host is up (0.00040s latency). Not shown: 65532 filtered ports PORT STATE SERVICE 22/tcp closed ssh 80/tcp open http 443/tcp open https MAC Address: 02:07:5E:78:45:78 (Unknown) ... User-agent: * fsocity.dic key-1-of-3.txt

### 2. getting a web shell and aiming for a real shell

With the password I could log into the wordpress admin site. First objective was to get some sort of web shell, or basically to get the ability to execute commands as the web site user. I'm sure there are plenty of ways of doing this, but for me after poking about the interface, I found the ability to edit plugin / template pages. I used this to inject a shell into 404.php. After that I could browse to a nonsense url, like /hello, and get the 404 page with my prompt in it. With the shell I was a

**Expected:** total 8 -r-------- 1 robot robot 33 Nov 13 2015 key-2-of-3.txt -rw-r--r-- 1 robot robot 39 Nov 13 2015 password.raw-md5

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
