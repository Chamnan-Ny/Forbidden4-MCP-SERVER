# Intertwined

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BA7E028D68AE29AE`
> Repository: jesusgavancho/ctf11
> Original path: Hackthebox/Soluciones/Battlegrounds/Intertwined.md
> Source: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Battlegrounds/Intertwined.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `jwt`
**Platform:** CTF 11
**Difficulty:** 

## Description

Nodejs 开了两个服务 Port 8080 静态路由 Port 8081 真实服务 const http = require("http"); const app = require("./app"); const server = http.createServer(app); const { API_PORT } = process.env; const port = process.env.PORT || API_PORT; server.listen(port, () => { console.log(Server running on port ${port}); }); require("./config/database").connect(); const express = require("express"); const bcrypt = require("bcryptjs"); const jwt = require("jsonwebtoken"); const bodyParser = require('body-parser'); const User = require("./model/user"); const auth = require("./middleware/auth"); const path = require('path'); const app = express(); const cookieParser = require('cookie-parser'); const ejs = require('ejs'); co

## Concept

Nodejs 开了两个服务 Port 8080 静态路由 Port 8081 真实服务 const http = require("http"); const app = require("./app"); const server = http.createServer(app); const { API_PORT } = process.env; const port = process.env.PORT || API_PORT; server.listen(port, () => { console.log(Server running on port ${port}); }); require("./config/database").connect(); const express = require("express"); const bcrypt = require("bcryptjs"); const jwt = require("jsonwebtoken"); const bodyParser = require('body-parser'); const User = require("./model/user"); const auth = require("./middleware/auth"); const path = require('path'); const app = express(); const cookieParser = require('cookie-parser'); const ejs = require('ejs'); co

## Objective

Reproduce the documented solution for Intertwined and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Web Service Nodejs

## Phases

### analysis: Web Service Nodejs

Nodejs 开了两个服务 Port 8080 静态路由 Port 8081 真实服务 const http = require("http"); const app = require("./app"); const server = http.createServer(app); const { API_PORT } = process.env; const port = process.env.PORT || API_PORT; server.listen(port, () => { console.log(Server running on port ${port}); }); require("./config/database").connect(); const express = require("express"); const bcrypt = require("bcryptjs"); const jwt = require("jsonwebtoken"); const bodyParser = require('body-parser'); const User

**Expected:** 在其中获得一个测试凭据
...
## Port 10000 Webmin 1.984

但是没有凭据啊，也不能爆破

## Source

- Repository: `jesusgavancho/ctf11`
- Path: `Hackthebox/Soluciones/Battlegrounds/Intertwined.md`
- Commit: `01e0979f6ff8b9a2c2e1c1184691caa743fb06ba`
- URL: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Battlegrounds/Intertwined.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
