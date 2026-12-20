# Earl

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EEF002CA73798603`
> Repository: jesusgavancho/ctf11
> Original path: Hackthebox/Soluciones/Battlegrounds/Earl.md
> Source: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Battlegrounds/Earl.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `hash_cracking`
**Platform:** CTF 11
**Difficulty:** 

## Description

const express = require("express"); const cookieParser = require('cookie-parser') const crypto = require('crypto'); const db = require('better-sqlite3')('/opt/credentials.db', {}); const app = express(); const secret = <REDACTED_SECRET>'; app.use(cookieParser(secret)); let credentials = { }; const hash = (token) => crypto.createHash('md5').update(token).digest('hex'); const data = db.prepare('SELECT * FROM credentials').all(); for(let i = 0; i  { if (!req.signedCookies.user) res.cookie('user', { admin:

## Concept

const express = require("express"); const cookieParser = require('cookie-parser') const crypto = require('crypto'); const db = require('better-sqlite3')('/opt/credentials.db', {}); const app = express(); const secret = <REDACTED_SECRET>'; app.use(cookieParser(secret)); let credentials = { }; const hash = (token) => crypto.createHash('md5').update(token).digest('hex'); const data = db.prepare('SELECT * FROM credentials').all(); for(let i = 0; i  { if (!req.signedCookies.user) res.cookie('user', { admin:

## Objective

Reproduce the documented solution for Earl and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Port 3000 Nodejs

## Tools

curl, wget, socat, python

## Phases

### analysis: Port 3000 Nodejs

const express = require("express"); const cookieParser = require('cookie-parser') const crypto = require('crypto'); const db = require('better-sqlite3')('/opt/credentials.db', {}); const app = express(); const secret = <REDACTED_SECRET>'; app.use(cookieParser(secret)); let credentials = { }; const hash = (token) => crypto.createHash('md5').update(token).digest('hex'); const data = db.prepare('SELECT * FROM credentials').all(); for(let i = 0; i < data.length; i++) { if(!credential

**Expected:** 可能的攻击方式
...
## Port 8000 Python
...
限制了仅本地才可访问，估计是用来提权的
...
## Port 1234 node inspect

可能通过 console 命令实现任意命令执行
...

## 提权

## Source

- Repository: `jesusgavancho/ctf11`
- Path: `Hackthebox/Soluciones/Battlegrounds/Earl.md`
- Commit: `01e0979f6ff8b9a2c2e1c1184691caa743fb06ba`
- URL: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Battlegrounds/Earl.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
