---
id: challenge-tryhackme-tryhack3m-subscribe-write-up-faafa4
name: TryHackMe | TryHack3M: Subscribe | Write-Up
description: > Source: https://blog.michweb.de/2024/06/16/tryhackme-tryhack3m-subscribe-write-up/ June 16, 2024 The _TryHack3M: Subscribe_ room hosted by TryHackMe challenges to help Hack3M reach 3M subscribers. More details can be found here: <https://tryhackme.com/r/room/subscribe> I used a Kali Linux VM in VirtualBox and connected to the TryHackMe machine via OpenVPN. * * * Table of Contents Toggle
category: web
triggers: [tryhackme tryhack3m subscribe write-up, web, tryhackme, tryhack3m, subscribe, write-up]
tools: [curl]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: url-writeups4-2026-12-03-68f1e2c5ea9b
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# TryHackMe | TryHack3M: Subscribe | Write-Up

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `url-writeups4-2026-12-03-68f1e2c5ea9b.json` (`TECH-929B76B0868597F5`)
**Source validation:** `imported`

## When to use

- TryHackMe | TryHack3M: Subscribe | Write-Up
- web

## Steps

### 1. Storyline

> Incident Storyline > > We have good news and bad news! The good news is that we are about to hit 3 million users on our platform, and the bad news is;Well, last night, the UnderGround (UG) Hackers attacked our website, `hackme.thm`, and took complete control. They were able to turn off the signup page, so there won’t be any new registrations. Given this, our user count is stuck at `2.99 Million`. > > Can you help us restore the registration panel on our site to reach our 3 million user milestone? > > Room Objectives > > To assist the HackM3.thm company in fixing the application, you need to: > > * Explore the web server and find the attack vectors leveraged by the attacker. > * Regain acce

**Expected:** Section objective confirmed.

### 2. Exploitation

> _Sometimes, the attacker leaves footprints that allow you to regain access to the server. Can you help HackM3 restore server access and get 3M subscribers?_ As usual, I started doing an nmap scan using `nmap -sV hackme.thm`. Doing a basic nmap scan. Apart from ports 22 and 80, port 8000 and 8089 were open for later tasks. * * * ### What is the invite code for the hackme.thm website? I started by visiting the webservice on port 80. First impression of the website. Clicking “Join NOW”, I was prompted to enter an Invite Code. Seeing the Sign up page. Trying random codes didn’t work. Before trying an SQL injection, I checked for some client-side hints and found an interesting file. function e(

**Expected:** Section objective confirmed.

### 3. Detection

> Investigating the Attack > > Our security department detected an alert about a web attack on the 4th of April, 2024. They have ingested the logs into Splunk, which can be accessed using the following credentials: > > **Username**| admin > ---|--- > **Password**| splunklab > **URL**| 10.10.219.64:8000 > > Your task is to analyse the logs and track the attacker’s footprints. > > Good luck. Now it was time to go to port 8000 and do some investigation. First impression of the splunk login page. First impression of the splunk home page. * * * ### How many logs are ingested in the Splunk instance? I wasn’t too firm with Splunk, but when I entered “index” into the search, I got some suggestions a

**Expected:** Section objective confirmed.

### 4. Conclusion

> Congratulations on making it this far! You have clearly completed the challenge and helped HackM3 reach 3M subscribers. We are thrilled that you’ve had the opportunity to learn some fascinating exploitation techniques while gaining valuable detection insights for this kind of attack. Keep up the great work! > > Let us know your thoughts on this room on our [Discord channel](https://discord.gg/tryhackme) or [X account](http://x.com/realtryhackme). See you around. ### I have successfully completed the room. Answer: _none_ * * * That concludes this CTF. Too bad the splunk part was not functional in the way it was intended to be, but I liked the different methods used to exploit the webservice

**Expected:** Section objective confirmed.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
