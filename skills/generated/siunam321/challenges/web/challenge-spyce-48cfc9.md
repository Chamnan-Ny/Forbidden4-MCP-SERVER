---
id: challenge-spyce-48cfc9
name: Spyce
description: Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆ Challenge difficulty: ★☆☆☆☆
category: web
triggers: [spyce, xss, hkcert ctf 2022]
tools: [python, file]
artifacts: [.zip, .txt]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-9c5a540de3a3
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Spyce

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-9c5a540de3a3.json` (`TECH-A2397FB7C9DBDF1D`)
**Source validation:** `imported`

## When to use

- Spyce
- xss
- HKCERT CTF 2022

## Steps

### 1. Find the flag

In this challenge, we can download an attachment: Dockerfile: chal-a: Spyce 2.1.3? Let's look at are there any public exploits via searchsploit: Some XSS exploits? That's not helpful, as I don't see any account that I can hijack. Hmm... Let's poking around the web page! Let's click on Hello, world! In here, we can there is a Source for this page! Which would be helpful for us! Hmm... Looks like the path GET parameter might vulnerable to Local File Inclusion (LFI)! Which in URL decoded: Armed wit Documented artifact: ┌──(root🌸siunam)-[~/ctf/HKCERT-CTF-2022/Web/Spyce] └─# unzip spyce_222c677640e7721636b146c58425aee3.zip Archive: spyce_222c677640e7721636b146c58425aee3.zip inflating: Dockerfile

**Expected:** %2Fhome%2Fspwnce%2Fwww%2Fdocs%2Fexamples%2Fhello.spy

### 2. Find the flag (command 2)

In this challenge, we can download an attachment: Dockerfile: chal-a: Spyce 2.1.3? Let's look at are there any public exploits via searchsploit: Some XSS exploits? That's not helpful, as I don't see any account that I can hijack. Hmm... Let's poking around the web page! Let's click on Hello, world! In here, we can there is a Source for this page! Which would be helpful for us! Hmm... Looks like the path GET parameter might vulnerable to Local File Inclusion (LFI)! Which in URL decoded: Armed wit Documented artifact: FROM python:2.7.18-buster COPY flag1 /flag1 COPY flag2 /flag2 RUN mv /flag2 /flag2-$(cat /dev/urandom | tr -dc 'a-zA-Z0-9' | fold -w 64 | head -n 1) RUN chown root /flag* && chmod 444 /flag* RUN pip install SQLAlchemy pysqlite RUN apt-get -y update && apt-get install -y sqlite cron RUN useradd spwnce --create-home USER spwnce WORKDIR /home/spwnce COPY spyce-2.1-3.zip /tmp RUN unzip /tmp/spyce-2.1-3.zip -d /tmp # fix the reserved word 'as' and 'with' COPY --chown=spwnce:spwn

**Expected:** %2Fhome%2Fspwnce%2Fwww%2Fdocs%2Fexamples%2Fhello.spy

### 3. Find the flag (command 3)

In this challenge, we can download an attachment: Dockerfile: chal-a: Spyce 2.1.3? Let's look at are there any public exploits via searchsploit: Some XSS exploits? That's not helpful, as I don't see any account that I can hijack. Hmm... Let's poking around the web page! Let's click on Hello, world! In here, we can there is a Source for this page! Which would be helpful for us! Hmm... Looks like the path GET parameter might vulnerable to Local File Inclusion (LFI)! Which in URL decoded: Armed wit Documented artifact: ┌──(root🌸siunam)-[~/ctf/HKCERT-CTF-2022/Web/Spyce] └─# searchsploit Spyce 2.1.3 -------------------------------------------------------------------------------------------------------- --------------------------------- Exploit Title | Path -------------------------------------------------------------------------------------------------------- --------------------------------- Spyce 2.1.3 - '/docs/examples/redirect.spy' Multiple Cross-Site Scripting Vulnerabilities | php/web

**Expected:** %2Fhome%2Fspwnce%2Fwww%2Fdocs%2Fexamples%2Fhello.spy

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
