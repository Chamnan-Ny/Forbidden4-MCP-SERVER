---
id: challenge-tryhackme-aoc-2024-side-quest-four-jaxafed-9617d1
name: TryHackMe: AoC 2024 Side Quest Four | jaxafed
description: > Source: https://jaxafed.github.io/posts/tryhackme-aoc2024_sidequest_four/ TryHackMe: AoC 2024 Side Quest Four TryHackMe: AoC 2024 Side Quest Four **Fourth Side Quest** started with discovering an **SQL injection** vulnerability in a web application on **Advent of Cyber Day 17** , which we exploited to dump the database. From the database, we discovered a URL pointing to a video, and in the video, we identified the keycard containing the password. After using this password to disable the firewall, we connected to an **SMB** share on the target as a guest. There, we found a spreadsheet file co
category: web
triggers: [tryhackme aoc 2024 side quest four jaxafed, tryhackme, web, aoc, side, quest, four, jaxafed]
tools: [curl]
artifacts: [.webp]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: url-writeups-2026-12-03-d8acfc56da6d
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# TryHackMe: AoC 2024 Side Quest Four | jaxafed

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `url-writeups-2026-12-03-d8acfc56da6d.json` (`TECH-CFE85E82EB2CFE9F`)
**Source validation:** `imported`

## When to use

- TryHackMe: AoC 2024 Side Quest Four | jaxafed
- TryHackMe
- web

## Steps

### 1. Finding the Keycard __

While solving the`Advent of Cyber Day 17` challenge, we investigated the logs from a CCTV web server using **Splunk** and scanning the machine hosting the **Splunk** instance reveals the CCTV web server running on port **8080**. [](/images/tryhackme_aoc2024_sidequest_four/web_8080_index.webp) On the web application, we find a login form at `http://10.10.143.134:8080/login.php`. [](/images/tryhackme_aoc2024_sidequest_four/web_8080_login.webp) Trying to bypass this form and log in as the `byte` user we discovered in the logs, we try a simple `SQL Injection` in the username with `byte';-- -`, and we can see that this works. [](/images/tryhackme_aoc2024_sidequest_four/web_8080_login_sqli.webp) B

**Expected:** Section objective confirmed; continue to the next documented step.

### 2. Side Quest __

Since we have the password on the keycard, we can move on to the side quest. As usual, we start by going to port`21337` on the target to disable the firewall. [](/images/tryhackme_aoc2024_sidequest_four/web_21337_index.webp) ### Initial Enumeration __ Now that the firewall is disabled, we can start with an`nmap` scan. __ ` 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 | $ nmap -T4 -n -sC -sV -Pn -p- 10.10.39.152 Nmap scan report for 10.10.39.152 Host is up (0.098s latency). Not shown: 65514 filtered tcp ports (no-response) PORT STATE SERVICE VERSION 53/tcp open domain Simple DNS Plus 80/tcp open http Microsoft IIS httpd 1

**Expected:** Section objective confirmed; continue to the next documented step.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
