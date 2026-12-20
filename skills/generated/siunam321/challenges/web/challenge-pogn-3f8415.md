---
id: challenge-pogn-3f8415
name: pogn
description: Solved by: @colonneil Contributor: @obeidat. 188 solves / 388 points Author: r2uwu2 Overall difficulty for me (From 1-10 stars): ★★☆☆☆☆☆☆☆☆
category: web
triggers: [pogn, general, la ctf 2024]
tools: [burpsuite, file, dig]
artifacts: [.zip, .json]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-90e0ce2c8bcb
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# pogn

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-90e0ce2c8bcb.json` (`TECH-F1AAF737D0C5F13D`)
**Source validation:** `imported`

## When to use

- pogn
- general
- LA CTF 2024

## Steps

### 1. Enumeration

Index page: In here, we can play a game called "Pong". <REDACTED_FLAG> When we lost the game, it pops up an alert box: Burp Suite HTTP history: As you can see, this web application communicates with the server using WebSocket (ws). Burp Suite WebSockets history: Hmm... Not sure what those data for. Not much we can do in here, let's dig through this web application's source code. In this challenge, we can download a file: By reading the source code, we have the following f

```bash
┌[siunam♥Mercury]-(~/ctf/LA-CTF-2024/web/pogn)-[2024.02.19|14:05:53(HKT)]
└> file pogn.zip
pogn.zip: Zip archive data, at least v2.0 to extract, compression method=deflate
┌[siunam♥Mercury]-(~/ctf/LA-CTF-2024/web/pogn)-[2024.02.19|14:05:54(HKT)]
└> unzip pogn.zip
Archive:  pogn.zip
  inflating: Dockerfile
  inflating: package.json
  inflating: package-lock.json
   creating: src/
  inflating: src/index.html
  inflating: src/style.css
  inflating: src/pogn.js
  inflating: src/server.js
```

**Expected:** [...] app.ws('/ws', (ws, req) => { [...] const Msg = { GAME_UPDATE: 0, CLIENT_UPDATE: 1, GAME_END: 2 }; [...] // check if there has been a winner // server wins if (ball[0] { try { const msg = JSON.parse(data); if (msg[0] === Msg.CLIENT_UPDATE) { const [ paddle, paddleV ] = msg[1]; if (!isNumArray(paddle) || !isNumArray(paddleV)) return; op = [clamp(paddle[0], 0, 50), paddle[1]]; opV = mul(normalize(paddleV), 2); } } catch (e) {} }); [...] ... [...] const clamp = (x, low, high) => min(

### 2. Exploitation

Hmm... I wonder what will happen when our user's X Y position and vector are 0? If our paddle stays in the Y middle axis, and vector X Y are 0, the game ball should just flies to the other end when it collides with us. To do so, we can use our browser console to patch the client-side JavaScript code: Nice! Here's the flag! Flag: <REDACTED_FLAG>

```bash
userPos = [0, 0];
v = [0, 0];
moved = true;
```

## Placeholders to review

`HKT`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
