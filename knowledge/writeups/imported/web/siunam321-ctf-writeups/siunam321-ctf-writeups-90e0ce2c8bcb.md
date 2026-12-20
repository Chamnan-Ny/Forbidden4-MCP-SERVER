# pogn

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F1AAF737D0C5F13D`
> Repository: siunam321/CTF-Writeups
> Original path: LA-CTF-2024/web/pogn/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/LA-CTF-2024/web/pogn/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** LA CTF 2024
**Difficulty:** 

## Description

Solved by: @colonneil Contributor: @obeidat. 188 solves / 388 points Author: r2uwu2 Overall difficulty for me (From 1-10 stars): ★★☆☆☆☆☆☆☆☆

## Concept

Solved by: @colonneil Contributor: @obeidat. 188 solves / 388 points Author: r2uwu2 Overall difficulty for me (From 1-10 stars): ★★☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for pogn and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Enumeration
- Exploitation

## Tools

burpsuite, file, dig

## Phases

### enumeration: Enumeration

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

**Expected:** [...]
app.ws('/ws', (ws, req) => {
  [...]
  const Msg = {
    GAME_UPDATE: 0,
    CLIENT_UPDATE: 1,
    GAME_END: 2
  };
     [...]
      // check if there has been a winner
      // server wins
      if (ball[0]  {
    try {
      const msg = JSON.parse(data);
      if (msg[0] === Msg.CLIENT_UPDATE) {
        const [ paddle, paddleV ] = msg[1];
        if (!isNumArray(paddle) || !isNumArray(paddleV)) return;
        op = [clamp(paddle[0], 0, 50), paddle[1]];
        opV = mul(normalize(paddleV), 2);
      }
    } catch (e) {}
  });
[...]
...
[...]
const clamp = (x, low, high) => min(

### exploitation: Exploitation

Hmm... I wonder what will happen when our user's X Y position and vector are 0? If our paddle stays in the Y middle axis, and vector X Y are 0, the game ball should just flies to the other end when it collides with us. To do so, we can use our browser console to patch the client-side JavaScript code: Nice! Here's the flag! Flag: <REDACTED_FLAG>

```javascript
userPos = [0, 0];
v = [0, 0];
moved = true;
```

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `LA-CTF-2024/web/pogn/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/LA-CTF-2024/web/pogn/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
