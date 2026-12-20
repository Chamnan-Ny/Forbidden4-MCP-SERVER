---
id: challenge-tryhackme-tryhack3m-bricks-heist-write-up-5f3a32
name: TryHackMe | TryHack3M: Bricks Heist | Write-Up
description: > Source: https://blog.michweb.de/2024/05/25/tryhack3m-bricks-heist/ May 25, 2024 The _TryHack3M: Bricks Heist_ room hosted by TryHackMe challenges to check how a culprit got into a server and to investigate what they did there. More details can be found here: <https://tryhackme.com/r/room/tryhack3mbricksheist> * * * Table of Contents Toggle
category: web
triggers: [tryhackme tryhack3m bricks heist write-up, web, tryhackme, tryhack3m, bricks, heist, write-up]
tools: [curl]
artifacts: [.conf]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: url-writeups4-2026-12-03-266deadf1679
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# TryHackMe | TryHack3M: Bricks Heist | Write-Up

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `url-writeups4-2026-12-03-266deadf1679.json` (`TECH-3AD7D3BD16FBCB2C`)
**Source validation:** `imported`

## When to use

- TryHackMe | TryHack3M: Bricks Heist | Write-Up
- web

## Steps

### 1. Challenge Introduction

> **From Three Million Bricks to Three Million Transactions!** > > Brick Press Media Co. was working on creating a brand-new web theme that represents a renowned wall using three million byte bricks. Agent Murphy comes with a streak of bad luck. And here we go again: the server is compromised, and they’ve lost access. > > > Can you hack back the server and identify what happened there? > > **Note:** Add `10.10.74.84 bricks.thm` to your **/etc/hosts** file. As suggested, I added the entry to my hosts file: cd /etc echo "10.10.74.84 bricks.thm" >> hosts cat hosts Adding entry to hosts file. * * *

**Expected:** Section objective confirmed.

### 2. What is the content of the hidden .txt file in the web folder?

To find the .txt file, I first did some basic reconnaissance by doing a simple port scan to check for open ports and the services running on them using `nmap -sV bricks.thm`. Scanning ports and services using Nmap. The scan showed four open ports: 22, 80, 443, 3306. To open the webservice in Firefox, I first had to accept the risk of of entering a website with a self-signed certificate. Accepting the risks. First impression of the website. I immediately noticed the WordPress favicon of the website. Opening /wp-admin confirmed it: Opening /wp-admin to confirm the usage of WordPress. The challenge information stated that someone installed a new web theme, so I assumed this was how the intruder

**Expected:** Section objective confirmed.

### 3. What is the name of the suspicious process?

I used `ps aux` to get all running processes. root 1 0.0 0.2 103168 11924 ? Ss 12:14 0:04 /sbin/init root 2 0.0 0.0 0 0 ? S 12:14 0:00 [kthreadd] root 3 0.0 0.0 0 0 ? I< 12:14 0:00 [rcu_gp] root 4 0.0 0.0 0 0 ? I< 12:14 0:00 [rcu_par_gp] root 5 0.0 0.0 0 0 ? I< 12:14 0:00 [slub_flushwq] root 6 0.0 0.0 0 0 ? I< 12:14 0:00 [netns] root 8 0.0 0.0 0 0 ? I< 12:14 0:00 [kworker/0:0H-kblockd] root 10 0.0 0.0 0 0 ? I< 12:14 0:00 [mm_percpu_wq] root 11 0.0 0.0 0 0 ? S 12:14 0:00 [rcu_tasks_rude_] root 12 0.0 0.0 0 0 ? S 12:14 0:00 [rcu_tasks_trace] root 13 0.0 0.0 0 0 ? S 12:14 0:00 [ksoftirqd/0] root 14 0.0 0.0 0 0 ? I 12:14 0:00 [rcu_sched] root 15 0.0 0.0 0 0 ? S 12:14 0:00 [migration/0] root 16 0

**Expected:** Section objective confirmed.

### 4. What is the service name affiliated with the suspicious process?

We already got that. Flag: `ubuntu.service` * * *

**Expected:** Section objective confirmed.

### 5. What is the log file name of the miner instance?

I guess the `nm-inet-dialog` was doing some malicious stuff, so I investigated the `/lib/NetworkManager` directory where the process was running. Investigating the /lib/NetworkManager directory. To get the contents of `inet.conf` I used `head inet.conf` because `cat` would only get the latest lines excluding the important first few lines. Viewing the first lines of inet.conf. This confirmed that this was indeed a Bitcoin Miner, and this file was keeping the logs. Flag: `inet.conf` * * *

**Expected:** Section objective confirmed.

### 6. What is the wallet address of the miner instance?

I was pretty sure the wallet address was encrypted in the ID, so I copied it over to CyberChef to decode it using the magic function: [CyberChef recipe](https://gchq.github.io/CyberChef/#recipe=Magic\(3,false,false,''\)&input=NTc1NzMxNGU2NTQ3NGU1OTYyNDg0YTRmNjU2ZDc4NzQ1NzU0NGU0MjRlNTc0NjQ4NTU1NDQ2Njg0ZDMwNzA3MzU5MzA2ODRiNjE2YzcwNTU1YTdhNTY2YjUyMzM1Mjc2NTQ2YjY4NmI2NTU3NTI0ODY0N2E1MjVhNTc0NjZmNzc1NDZiNjQzMzRkNmIzNDdhNTI2ZDY4NWE2MjU1MzEzNDU5MzE2ODczNjM2YjM1MzY2MjQ3MzE1YTRkMzA0NTMxNTk1NTY0NDc2MTMwMzU1ODY0NDg2YzYxNTc0NTRhMzU1NzU0NGE1NjRlNDUzOTU5NTU2ZTRhNjg1MjQ2NDk3YTU5MzIzNTUzNjMzMDM5NDg1MjZhNGE2YjUyNDY0YTdhNTQ2ZDcwNmI2NTQ2NmM1MjUwNTQzMDNk&oeol=FF) 5757314e65474e5962484a4f656d787457544e424e574648

**Expected:** Section objective confirmed.

### 7. The wallet address used has been involved in transactions between wallets belonging to which threat group?

I investigated the wallet address using the blockchain.com explorer: <https://www.blockchain.com/explorer/addresses/btc/bc1qyk79fcp9hd5kreprce89tkh4wrtl8avt4l67qa> It had a total of 7 transactions: Getting an overview of the transactions. I searched all 7 address on google and found one interesting one: `bc1q5jqgm7nvrhaw2rh2vk0dk8e4gg5g373g0vz07r` There are multiple articles on it, including this one: <https://ofac.treasury.gov/recent-actions/20240220> Reading an article about the wallet address. Apparently, it is used by an affiliated of the LockBit Ransomware group. Flag: `LockBit` * * * That concludes this CTF. It was a bit tough to find the correct process/service, but overall not too mu

**Expected:** Section objective confirmed.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
