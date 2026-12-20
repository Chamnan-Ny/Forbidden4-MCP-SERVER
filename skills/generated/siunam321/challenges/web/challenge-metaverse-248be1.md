---
id: challenge-metaverse-248be1
name: metaverse
description: Overall difficulty for me (From 1-10 stars): ★★★★☆☆☆☆☆☆ 346 solves / 236 points
category: web
triggers: [metaverse, xss, la ctf 2023]
tools: [file]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-8a612bc2ed85
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# metaverse

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-8a612bc2ed85.json` (`TECH-FD473AFA876A9967`)
**Source validation:** `imported`

## When to use

- metaverse
- xss
- LA CTF 2023

## Steps

### 1. Enumeration

In this challenge, we can download a file: But before we look at that JavaScript source code, let's check out the home page: Oof, it hurts my eyes. Anyway, when we go to /, it redirects us to /login. In here, we can login to meta, and register a meta account. Let's try to register an account: As you can see, we can add a friend to metafriend, and create a new metapost. We can try to add a friend: In here, we see the username and display name is being _reflected_ to the page. Then, we can try to

```bash
┌[siunam♥earth]-(~/ctf/LA-CTF-2023/Web/metaverse)-[2023.02.11|12:21:45(HKT)]
└> file index.js
index.js: JavaScript source, ASCII text
```

**Expected:** we see the username and display name is being _reflected_ to the page.

### 2. Enumeration (command 2)

In this challenge, we can download a file: But before we look at that JavaScript source code, let's check out the home page: Oof, it hurts my eyes. Anyway, when we go to /, it redirects us to /login. In here, we can login to meta, and register a meta account. Let's try to register an account: As you can see, we can add a friend to metafriend, and create a new metapost. We can try to add a friend: In here, we see the username and display name is being _reflected_ to the page. Then, we can try to

```bash
const express = require("express");
const path = require("path");
const fs = require("fs");
const cookieParser = require("cookie-parser");
const { v4: uuid } = require("uuid");
```

**Expected:** we see the username and display name is being _reflected_ to the page.

### 3. Enumeration (command 3)

In this challenge, we can download a file: But before we look at that JavaScript source code, let's check out the home page: Oof, it hurts my eyes. Anyway, when we go to /, it redirects us to /login. In here, we can login to meta, and register a meta account. Let's try to register an account: As you can see, we can add a friend to metafriend, and create a new metapost. We can try to add a friend: In here, we see the username and display name is being _reflected_ to the page. Then, we can try to

```bash
const flag = process.env.FLAG;
const port = parseInt(process.env.PORT) || 8080;
const adminpw = process.env.ADMINPW || "placeholder";
```

**Expected:** we see the username and display name is being _reflected_ to the page.

### 4. Exploitation

In this challenge's description, we can send a URL to the admin bot to view our metapost: So, we need to find some client-side vulnerability, like XSS (Cross-Site Scripting), CSRF (Cross-Site Request Forgery).* This would enable us to read the bot's cookie. However, remeber the cookie's HttpOnly attribute is set to true? That being said, we can't use the JavaScript document.cookie API to access the admin bot's cookie: Luckly, the flag is the admin bot's display name, if we somehow leak it, we ca Documented artifact: // Wait the window is fully loaded window.onload = function (){ var username = 'siunam'; // Construct the require POST parameters var data = 'username=' + encodeURIComponent(username); // Add our username to friend list upon visit fetch('https://metaverse.lac.tf/friend', { method: 'POST', mode: 'no-cors', body: data, headers: { "Content-Type": "application/x-www-form-urlencoded", } } ) };

## Placeholders to review

`HKT`, `PORT`, `ADMINPW`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
