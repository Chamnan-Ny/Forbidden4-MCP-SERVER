---
id: challenge-intertwined-df408f
name: Intertwined
description: Nodejs 开了两个服务 Port 8080 静态路由 Port 8081 真实服务 const http = require("http"); const app = require("./app"); const server = http.createServer(app); const { API_PORT } = process.env; const port = process.env.PORT || API_PORT; server.listen(port, () => { console.log(Server running on port ${port}); }); require("./config/database").connect(); const express = require("express"); const bcrypt = require("bcryptjs"); const jwt = require("jsonwebtoken"); const bodyParser = require('body-parser'); const User = require("./model/user"); const auth = require("./middleware/auth"); const path = require('path'); 
category: web
triggers: [intertwined, jwt, ctf 11]
tools: []
artifacts: [.log]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: jesusgavancho-ctf11-1a093758597b
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Intertwined

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-ctf11-1a093758597b.json` (`TECH-BA7E028D68AE29AE`)
**Source validation:** `imported`

## When to use

- Intertwined
- jwt
- CTF 11

## Steps

### 1. Web Service Nodejs

Nodejs 开了两个服务 Port 8080 静态路由 Port 8081 真实服务 const http = require("http"); const app = require("./app"); const server = http.createServer(app); const { API_PORT } = process.env; const port = process.env.PORT || API_PORT; server.listen(port, () => { console.log(Server running on port ${port}); }); require("./config/database").connect(); const express = require("express"); const bcrypt = require("bcryptjs"); const jwt = require("jsonwebtoken"); const bodyParser = require('body-parser'); const User

**Expected:** 在其中获得一个测试凭据 ... ## Port 10000 Webmin 1.984 但是没有凭据啊，也不能爆破

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
