---
id: challenge-picnicnic-b848d7
name: Picnicnic
description: So, hit Ctrl+Shift+I and navigate to the Network tab (red). Then pres Ctrl+R to refresh the page and receive all request and response headers again (this includes cookies). Click on the first item you seee, in my case the IP of the webserver (green). On the right you should see a headers tab open and as you can see, there is another part of the flag (yellow). I read through the whole items list and saw no more, so I tried refreshing the page, and sure enough a different response from the server again! Here is the base64 TkVUT057MHVyX2MwMGtpZVNfNHJlXzR3ZXMwbWUhfQ==
category: web
triggers: [picnicnic, general, unknown]
tools: [burpsuite, python]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: xnomas-neton-writeups-2021-653a28888898
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Picnicnic

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `xnomas-neton-writeups-2021-653a28888898.json` (`TECH-AD6811C65D996FA9`)
**Source validation:** `imported`

## When to use

- Picnicnic
- general
- Unknown

## Steps

### 1. Web

Again, before opening I ran webctf: Documented artifact: NETON{0u

**Expected:** webctf http://{target_ip}:8001/ ============= COMMENTS ============= [+] 1 : Uuuuummmmmmmmmmmmmmmmm :^) ============= SCRIPTS ============= ============= IMAGES ============= sources: -------- [+] 1 : static/cookie1.jpg [+] 2 : static/cookie2.jpg [+] 3 : static/cookie3.jpg [+] 4 : static/cookie4.jpg alts: ----- [+] 1 : No alt [+] 2 : No alt [+] 3 : No alt [+] 4 : No alt =================== INTERESTING HEADERS =================== Set-Cookie : flag=TkVUT057MHV; Path=/ Server : Werkzeug/1.0.1 Pytho

### 2. Inspecting headers

So, hit Ctrl+Shift+I and navigate to the Network tab (red). Then pres Ctrl+R to refresh the page and receive all request and response headers again (this includes cookies). Click on the first item you seee, in my case the IP of the webserver (green). On the right you should see a headers tab open and as you can see, there is another part of the flag (yellow). I read through the whole items list and saw no more, so I tried refreshing the page, and sure enough a different response from the server Documented artifact: NETON{0ur_c00kie

### 3. Inspecting headers (command 2)

So, hit Ctrl+Shift+I and navigate to the Network tab (red). Then pres Ctrl+R to refresh the page and receive all request and response headers again (this includes cookies). Click on the first item you seee, in my case the IP of the webserver (green). On the right you should see a headers tab open and as you can see, there is another part of the flag (yellow). I read through the whole items list and saw no more, so I tried refreshing the page, and sure enough a different response from the server Documented artifact: NETON{0ur_c00kieS_4re_4w

### 4. Inspecting headers (command 3)

So, hit Ctrl+Shift+I and navigate to the Network tab (red). Then pres Ctrl+R to refresh the page and receive all request and response headers again (this includes cookies). Click on the first item you seee, in my case the IP of the webserver (green). On the right you should see a headers tab open and as you can see, there is another part of the flag (yellow). I read through the whole items list and saw no more, so I tried refreshing the page, and sure enough a different response from the server Documented artifact: <REDACTED_FLAG>

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
