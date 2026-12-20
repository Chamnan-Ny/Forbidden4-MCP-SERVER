# Referrrrer

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-66E4EF6804C8480A`
> Repository: siunam321/CTF-Writeups
> Original path: HeroCTF-v5/Web/Referrrrer/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/HeroCTF-v5/Web/Referrrrer/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** HeroCTF V 5
**Difficulty:** 

## Description

193 solves / 50 points Difficulty: Easy Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

193 solves / 50 points Difficulty: Easy Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Referrrrer and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Enumeration
- Enumeration (command 2)

## Tools

file, docker

## Phases

### enumeration: Enumeration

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

**Expected:** [...]
server {
    listen 80;
    server_name example.com;

    location / {
        proxy_pass http://express_app;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }

    location /admin {
        if ($http_referer !~* "^https://admin\.internal\.com") {
            return 403;
        }

        proxy_pass http://express_app;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
[...]

### enumeration: Enumeration (command 2)

Home page: Seems empty?? In this challenge, we can download a file: In app/index.js, we see this: When we send a GET request to /admin, if the request header Referer is strictly equal to YOU_SHOUD_NOT_PASS!, it'll response us with the flag. With that said, we have to some how pass the header check... In nginx/nginx.conf, we can see there's a rule for location /admin: If the Referer header is equal to https://admin.internal.com, it'll let us pass go to /admin. So... We need to provide Referer hea

```js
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

**Expected:** [...]
server {
    listen 80;
    server_name example.com;

    location / {
        proxy_pass http://express_app;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }

    location /admin {
        if ($http_referer !~* "^https://admin\.internal\.com") {
            return 403;
        }

        proxy_pass http://express_app;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
[...]

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `HeroCTF-v5/Web/Referrrrer/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/HeroCTF-v5/Web/Referrrrer/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
