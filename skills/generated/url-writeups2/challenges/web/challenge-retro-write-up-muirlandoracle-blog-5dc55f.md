---
id: challenge-retro-write-up-muirlandoracle-blog-5dc55f
name: Retro — Write-up | MuirlandOracle | Blog
description: > Source: https://muirlandoracle.co.uk/2020/01/06/retro-write-up/ * * * **Challenge Link:**<https://tryhackme.com/room/retro> * * * **Contents** 1 Enumeration: 2 Exploitation: 3 Privilege Escalation: * * * Retro is a box from Darkstar7471 consisting of a virtual machine running a windows web server. We’re tasked with enumerating, gaining access and escalating our privileges. This write up is a snapshot from my full [THM Advent Challenges](https://muirlandoracle.co.uk/2020/01/06/tryhackme-christmas-2019-challenge-write-up/) write up. Let’s get started!
category: web
triggers: [retro write-up muirlandoracle blog, web, retro, write-up, muirlandoracle, blog]
tools: [curl]
artifacts: [.png]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: url-writeups2-2026-12-03-cac10d66939b
source_type: challenge
version: 1.0.0
level: advanced
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Retro — Write-up | MuirlandOracle | Blog

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `url-writeups2-2026-12-03-cac10d66939b.json` (`TECH-EEFFB07E2587319E`)
**Source validation:** `imported`

## When to use

- Retro — Write-up | MuirlandOracle | Blog
- web

## Steps

### 1. Enumeration:

If you try to enumerate this machine, you’ll notice the first of Darkstar’s little challenges designed to make this more difficult. The VM will not respond to ping requests, and will always appear down if we scan it with Nmap as normal. In order to get any meaningful results, we have to include the `-Pn` switch in the nmap command, like so: sudo nmap -Pn -sV -p- -vv <machine-ip> [](https://miro.medium.com/max/847/1*4_Je1bLygR2JGKdNsFj7Og.png)nmap results So, we have two ports open: 80 running a HTTP server, and 3389 running an ms-wbt-server. We’ll focus on the webserver first, but we will be coming back to port 3389 later. Head to `http://<machine-ip>` and we’ll see what we have running: [](

**Expected:** Section objective confirmed; continue to the next documented step.

### 2. Exploitation:

The eagle-eyed hacker might have noticed that there is a Log in button over on the right hand side of the page. By merit of experience I’m going to suggest that you ignore it for now, although by all means log in with the credentials we’ve found if you’d like. For now though it is the next in a long line of dead-ends that Darkstar has kindly set up for us to fall into. Instead we’re going to think back to that other port we found in our nmap scan — port 3389, hosting an ms-wbt-server. This port allows us to get a remote desktop session with the target computer, so from here on out we’ll be using a GUI. Due to the windows firewall being a pain in the rear end, rdesktop will not work for this,

**Expected:** Section objective confirmed; continue to the next documented step.

### 3. Privilege Escalation:

The third question gave a lot of people (myself included) a huge challenge for a very long time. If we look at the hint for the last question, it tells us to look at what the user was trying to do last time they were logged in. This points us towards the user’s internet search history, so let’s open that up and see what we can find: [](https://miro.medium.com/max/1920/1*gZ5YMJoOV1sTO976D7b5mg.png)CVE-2019–1388 Searches Down at the bottom of the history we can see that the user was trying to figure out how to patch `CVE-2019-1388` — maybe this means that the machine is vulnerable to it? A quick Google search tells us that `CVE-2019-1388` involves manipulating a system process into opening a w

**Expected:** Section objective confirmed; continue to the next documented step.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
