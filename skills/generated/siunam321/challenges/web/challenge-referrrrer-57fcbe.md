---
id: challenge-referrrrer-57fcbe
name: Referrrrer
description: 193 solves / 50 points Difficulty: Easy Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [referrrrer, general, heroctf v 5]
tools: [file, docker]
artifacts: [.conf, .zip, .json, .yml, .log]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-eb63ac6fa659
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Referrrrer

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-eb63ac6fa659.json` (`TECH-66E4EF6804C8480A`)
**Source validation:** `imported`

## When to use

- Referrrrer
- general
- HeroCTF V 5

## Steps

### 1. Enumeration

Home page: Seems empty?? In this challenge, we can download a file: In app/index.js, we see this: When we send a GET request to /admin, if the request header Referer is strictly equal to YOU_SHOUD_NOT_PASS!, it'll response us with the flag. With that said, we have to some how pass the header check... In nginx/nginx.conf, we can see there's a rule for location /admin: If the Referer header is equal to https://admin.internal.com, it'll let us pass go to /admin. So... We need to provide Referer hea

```bash
┌[siunam♥earth]-(~/ctf/HeroCTF-v5/Web/Referrrrer)-[2023.05.13|13:58:02(HKT)]
└> file Referrrrer.zip
Referrrrer.zip: Zip archive data, at least v1.0 to extract, compression method=store
┌[siunam♥earth]-(~/ctf/HeroCTF-v5/Web/Referrrrer)-[2023.05.13|13:58:03(HKT)]
└> unzip Referrrrer.zip
Archive:  Referrrrer.zip
   creating: app/
  inflating: app/package.json
  inflating: app/index.js
  inflating: app/package-lock.json
  inflating: app/Dockerfile
  inflating: docker-compose.yml
   creating: nginx/
  inflating: nginx/nginx.conf
```

**Expected:** [...] server { listen 80; server_name example.com; location / { proxy_pass http://express_app; proxy_set_header Host $host; proxy_set_header X-Real-IP $remote_addr; } location /admin { if ($http_referer !~* "^https://admin\.internal\.com") { return 403; } proxy_pass http://express_app; proxy_set_header Host $host; proxy_set_header X-Real-IP $remote_addr; } } [...]

### 2. Enumeration (command 2)

Home page: Seems empty?? In this challenge, we can download a file: In app/index.js, we see this: When we send a GET request to /admin, if the request header Referer is strictly equal to YOU_SHOUD_NOT_PASS!, it'll response us with the flag. With that said, we have to some how pass the header check... In nginx/nginx.conf, we can see there's a rule for location /admin: If the Referer header is equal to https://admin.internal.com, it'll let us pass go to /admin. So... We need to provide Referer hea

```bash
const express = require("express")
const app = express()

app.get("/", (req, res) => {
    res.send("Hello World!");
})

app.get("/admin", (req, res) => {
    if (req.header("referer") === "YOU_SHOUD_NOT_PASS!") {
        return res.send(process.env.FLAG);
    }

    res.send("Wrong header!");
})

app.listen(3000, () => {
    console.log("App listening on port 3000");
})
```

**Expected:** [...] server { listen 80; server_name example.com; location / { proxy_pass http://express_app; proxy_set_header Host $host; proxy_set_header X-Real-IP $remote_addr; } location /admin { if ($http_referer !~* "^https://admin\.internal\.com") { return 403; } proxy_pass http://express_app; proxy_set_header Host $host; proxy_set_header X-Real-IP $remote_addr; } } [...]

## Placeholders to review

`HKT`, `YOU_SHOUD_NOT_PASS`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
