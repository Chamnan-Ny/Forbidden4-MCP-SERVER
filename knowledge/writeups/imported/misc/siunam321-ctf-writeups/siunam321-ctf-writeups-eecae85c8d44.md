# impossible-golf

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-133308F3BC7F8FB3`
> Repository: siunam321/CTF-Writeups
> Original path: San-Diego-CTF-2024/Misc/impossible-golf/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/San-Diego-CTF-2024/Misc/impossible-golf/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** San Diego CTF 2024
**Difficulty:** 

## Description

Solved by: @siunam 86 solves / 125 points Difficulty: Easy Author: Infernis Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Solved by: @siunam 86 solves / 125 points Difficulty: Easy Author: Infernis Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for impossible-golf and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Enumeration
- Enumeration (command 2)
- Find the Flag

## Tools

file

## Phases

### enumeration: Enumeration

In this challenge, we can connect to the challenge instance via WebSocket proxy: Index page: In here, we can play a golf web game! By viewing the source page (Ctrl + U), we can see that there's a JavaScript file being loaded: Let's read those JavaScript code! /golf.js: As you can see, the web game uses WebSocket to communicate with the server! When our mouse is pressed and released, it'll send a WebSocket message with type launch to the server, which launches our ball to the direction that we wa

```bash
┌[siunam♥Mercury]-(~/ctf/San-Diego-CTF-2024/Misc/impossible-golf)-[2024.05.13|14:36:40(HKT)]
└> wsrx connect wss://ctf.sdc.tf/api/proxy/c0120805-0c18-4383-ba42-045c18afa378
2024-05-13T06:37:10.730609Z  INFO wsrx::cli::connect: Hi, I am not RX, RX is here -> 127.0.0.1:43677
2024-05-13T06:37:10.730651Z  WARN wsrx::cli::connect: wsrx will not report non-critical errors by default, you can set `RUST_LOG=wsrx=debug` to see more details.
```

**Expected:** [...]

[...]
...
[...]
const ws = new WebSocket(window.location.href.replace(/^http/, "ws").replace(/\/$/, "").replace(/^https/, "wss"));
[...]
document.addEventListener("mouseup", e => {
    mousedown = false;
    mouse.x2 = e.x;
    mouse.y2 = e.y;
    if (ws.readyState === ws.OPEN) {
        ws.send(JSON.stringify({
            type: "launch",
            value: {
                dx: (mouse.x1 - mouse.x2) / SLOWNESS,
                dy: (mouse.y1 - mouse.y2) / SLOWNESS
            }
        }));
    }
});
[...]
...
[...]
ws.addEventListener("message", msg => {
    let data;
    try {
        data = JSON.parse(msg.data);
    } catch(e) {}
    switch(data.type) {
        case "colliders":
            colliders = data.value;
        break;
        case "ball":
            ball = {
                ...data.value,
                r: 12
            };
        break;
        case "flag":
            flag = data.value;
        break;
        case "congrats":
            document.body.innerHTML = `Thank you so much a for to playing my game! ` + data.value;
        case "start":
            draw();
        break;
    }
});
[...]
...
[..

### enumeration: Enumeration (command 2)

In this challenge, we can connect to the challenge instance via WebSocket proxy: Index page: In here, we can play a golf web game! By viewing the source page (Ctrl + U), we can see that there's a JavaScript file being loaded: Let's read those JavaScript code! /golf.js: As you can see, the web game uses WebSocket to communicate with the server! When our mouse is pressed and released, it'll send a WebSocket message with type launch to the server, which launches our ball to the direction that we wa

```bash
┌[siunam♥Mercury]-(~/ctf/San-Diego-CTF-2024/Misc/impossible-golf)-[2024.05.13|14:41:28(HKT)]
└> file server.js
server.js: JavaScript source, ASCII text, with CRLF line terminators
```

**Expected:** [...]

[...]
...
[...]
const ws = new WebSocket(window.location.href.replace(/^http/, "ws").replace(/\/$/, "").replace(/^https/, "wss"));
[...]
document.addEventListener("mouseup", e => {
    mousedown = false;
    mouse.x2 = e.x;
    mouse.y2 = e.y;
    if (ws.readyState === ws.OPEN) {
        ws.send(JSON.stringify({
            type: "launch",
            value: {
                dx: (mouse.x1 - mouse.x2) / SLOWNESS,
                dy: (mouse.y1 - mouse.y2) / SLOWNESS
            }
        }));
    }
});
[...]
...
[...]
ws.addEventListener("message", msg => {
    let data;
    try {
        data = JSON.parse(msg.data);
    } catch(e) {}
    switch(data.type) {
        case "colliders":
            colliders = data.value;
        break;
        case "ball":
            ball = {
                ...data.value,
                r: 12
            };
        break;
        case "flag":
            flag = data.value;
        break;
        case "congrats":
            document.body.innerHTML = `Thank you so much a for to playing my game! ` + data.value;
        case "start":
            draw();
        break;
    }
});
[...]
...
[..

### flag_recovery: Find the Flag

Armed with the above information, we can get the flag by just sending WebSocket message type cheat 3 times! To do so, we can use our browser console: This JavaScript code will send WebSocket message type cheat every 1 second. Nice! We got the flag! Flag: <REDACTED_FLAG>

```javascript
setInterval(() => {
    ws.send(JSON.stringify({type: "cheat"}));
}, 1000);
```

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `San-Diego-CTF-2024/Misc/impossible-golf/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/San-Diego-CTF-2024/Misc/impossible-golf/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
