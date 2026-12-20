---
id: challenge-takedown-fc7f59
name: Takedown
description: The key to all of these is the 'keyed' user agent, which must be present or the request will be rejected. Registering a new agent: Reading commands to invoke from the c2 (not necessary for walkthrough): Reading arbitrary files on the c2: Writing arbitrary files on the c2 (not necessary for walkthrough): asking the webserver agent to download a revshell: exec is one of the c2 commands that invokes a system shell execute. the result is not returned. invoking the revshell above was done with exec chmod +x client && ./client.
category: web
triggers: [takedown, general, tryhackme]
tools: [wget, python, file]
artifacts: [.txt]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: chrispritchard-ctf-writeups-c5c4a31337e9
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
optional_tools: [ghidra]
---
# Takedown

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `chrispritchard-ctf-writeups-c5c4a31337e9.json` (`TECH-7B91B0FC321B0E71`)
**Source validation:** `imported`

## When to use

- Takedown
- general
- TryHackMe

## Steps

### 1. Example Web Requests to the C2 Server.

The key to all of these is the 'keyed' user agent, which must be present or the request will be rejected. Registering a new agent: Reading commands to invoke from the c2 (not necessary for walkthrough): Reading arbitrary files on the c2: Writing arbitrary files on the c2 (not necessary for walkthrough): asking the webserver agent to download a revshell: exec is one of the c2 commands that invokes a system shell execute. the result is not returned. invoking the revshell above was done with exec c Documented artifact: GET /api/agents/fakeuid/command HTTP/1.1 Host: takedown.thm.local User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:102.0) Gecko/20100101 Firefox/102.0 z.5.x.2.l.8.y.5 Connection: close

**Expected:** POST /api/agents/register HTTP/1.1 Host: takedown.thm.local User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:102.0) Gecko/20100101 Firefox/102.0 z.5.x.2.l.8.y.5 Connection: close Content-Type: application/json Content-Length: 43 {"uid":"fakeuid","hostname":"fakehost"} ... POST /api/agents/fakeuid/upload HTTP/1.1 Host: takedown.thm.local User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:102.0) Gecko/20100101 Firefox/102.0 z.5.x.2.l.8.y.5 Connection: close Content-Type: application/

### 2. Example Web Requests to the C2 Server. (command 2)

The key to all of these is the 'keyed' user agent, which must be present or the request will be rejected. Registering a new agent: Reading commands to invoke from the c2 (not necessary for walkthrough): Reading arbitrary files on the c2: Writing arbitrary files on the c2 (not necessary for walkthrough): asking the webserver agent to download a revshell: exec is one of the c2 commands that invokes a system shell execute. the result is not returned. invoking the revshell above was done with exec c Documented artifact: POST /api/agents/fakeuid/download HTTP/1.1 Host: takedown.thm.local User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:102.0) Gecko/20100101 Firefox/102.0 z.5.x.2.l.8.y.5 Connection: close Content-Type: application/json Content-Length: 45 {"file":"test.txt", "data":"test" }

**Expected:** POST /api/agents/register HTTP/1.1 Host: takedown.thm.local User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:102.0) Gecko/20100101 Firefox/102.0 z.5.x.2.l.8.y.5 Connection: close Content-Type: application/json Content-Length: 43 {"uid":"fakeuid","hostname":"fakehost"} ... POST /api/agents/fakeuid/upload HTTP/1.1 Host: takedown.thm.local User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:102.0) Gecko/20100101 Firefox/102.0 z.5.x.2.l.8.y.5 Connection: close Content-Type: application/

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
