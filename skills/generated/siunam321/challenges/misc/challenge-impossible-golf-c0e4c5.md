---
id: challenge-impossible-golf-c0e4c5
name: impossible-golf
description: Solved by: @siunam 86 solves / 125 points Difficulty: Easy Author: Infernis Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: misc
triggers: [impossible-golf, general, san diego ctf 2024]
tools: [file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: siunam321-ctf-writeups-eecae85c8d44
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# impossible-golf

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-eecae85c8d44.json` (`TECH-133308F3BC7F8FB3`)
**Source validation:** `imported`

## When to use

- impossible-golf
- general
- San Diego CTF 2024

## Steps

### 1. Enumeration

In this challenge, we can connect to the challenge instance via WebSocket proxy: Index page: In here, we can play a golf web game! By viewing the source page (Ctrl + U), we can see that there's a JavaScript file being loaded: Let's read those JavaScript code! /golf.js: As you can see, the web game uses WebSocket to communicate with the server! When our mouse is pressed and released, it'll send a WebSocket message with type launch to the server, which launches our ball to the direction that we wa

```bash
┌[siunam♥Mercury]-(~/ctf/San-Diego-CTF-2024/Misc/impossible-golf)-[2024.05.13|14:36:40(HKT)]
└> wsrx connect wss://ctf.sdc.tf/api/proxy/c0120805-0c18-4383-ba42-045c18afa378
2024-05-13T06:37:10.730609Z  INFO wsrx::cli::connect: Hi, I am not RX, RX is here -> 127.0.0.1:43677
2024-05-13T06:37:10.730651Z  WARN wsrx::cli::connect: wsrx will not report non-critical errors by default, you can set `RUST_LOG=wsrx=debug` to see more details.
```

**Expected:** [...] [...] ... [...] const ws = new WebSocket(window.location.href.replace(/^http/, "ws").replace(/\/$/, "").replace(/^https/, "wss")); [...] document.addEventListener("mouseup", e => { mousedown = false; mouse.x2 = e.x; mouse.y2 = e.y; if (ws.readyState === ws.OPEN) { ws.send(JSON.stringify({ type: "launch", value: { dx: (mouse.x1 - mouse.x2) / SLOWNESS, dy: (mouse.y1 - mouse.y2) / SLOWNESS } })); } }); [...] ... [...] ws.addEventListener("message", msg => { let data; try { data = JSON.parse(m

### 2. Enumeration (command 2)

In this challenge, we can connect to the challenge instance via WebSocket proxy: Index page: In here, we can play a golf web game! By viewing the source page (Ctrl + U), we can see that there's a JavaScript file being loaded: Let's read those JavaScript code! /golf.js: As you can see, the web game uses WebSocket to communicate with the server! When our mouse is pressed and released, it'll send a WebSocket message with type launch to the server, which launches our ball to the direction that we wa

```bash
┌[siunam♥Mercury]-(~/ctf/San-Diego-CTF-2024/Misc/impossible-golf)-[2024.05.13|14:41:28(HKT)]
└> file server.js
server.js: JavaScript source, ASCII text, with CRLF line terminators
```

**Expected:** [...] [...] ... [...] const ws = new WebSocket(window.location.href.replace(/^http/, "ws").replace(/\/$/, "").replace(/^https/, "wss")); [...] document.addEventListener("mouseup", e => { mousedown = false; mouse.x2 = e.x; mouse.y2 = e.y; if (ws.readyState === ws.OPEN) { ws.send(JSON.stringify({ type: "launch", value: { dx: (mouse.x1 - mouse.x2) / SLOWNESS, dy: (mouse.y1 - mouse.y2) / SLOWNESS } })); } }); [...] ... [...] ws.addEventListener("message", msg => { let data; try { data = JSON.parse(m

### 3. Find the Flag

Armed with the above information, we can get the flag by just sending WebSocket message type cheat 3 times! To do so, we can use our browser console: This JavaScript code will send WebSocket message type cheat every 1 second. Nice! We got the flag! Flag: <REDACTED_FLAG>

```bash
setInterval(() => {
    ws.send(JSON.stringify({type: "cheat"}));
}, 1000);
```

## Placeholders to review

`HKT`, `INFO`, `WARN`, `RUST_LOG`, `CRLF`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
