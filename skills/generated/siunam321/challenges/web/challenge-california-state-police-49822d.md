---
id: challenge-california-state-police-49822d
name: california-state-police
description: Overall difficulty for me (From 1-10 stars): ★★★★★★★★★☆ 40 solves / 480 points
category: web
triggers: [california-state-police, xss, la ctf 2023]
tools: [file]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-511dc3f68fbc
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# california-state-police

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-511dc3f68fbc.json` (`TECH-E1FD71227A22557D`)
**Source validation:** `imported`

## When to use

- california-state-police
- xss
- LA CTF 2023

## Steps

### 1. Enumeration

In this challenge, we can download a file: Let's look at that JavaScript source code file! TL;DR: The source code is very same as another web challenge: metaverse. In line 31 - 41, we see this: In here, the flag is in /flag route, and we need to send a POST request and cookie adminpw. In line 43 - 49, we see this: As you can see, the web application set a CSP (Content Security Policy). Content Security Policy (CSP) is an added layer of security that helps to detect and mitigate certain types of

```bash
┌[siunam♥earth]-(~/ctf/LA-CTF-2023/Web/california-state-police)-[2023.02.12|15:36:12(HKT)]
└> file index.js
index.js: JavaScript source, ASCII text
```

**Expected:** we see this: In here, the flag is in /flag route, and we need to send a POST request and cookie adminpw.

### 2. Enumeration (command 2)

In this challenge, we can download a file: Let's look at that JavaScript source code file! TL;DR: The source code is very same as another web challenge: metaverse. In line 31 - 41, we see this: In here, the flag is in /flag route, and we need to send a POST request and cookie adminpw. In line 43 - 49, we see this: As you can see, the web application set a CSP (Content Security Policy). Content Security Policy (CSP) is an added layer of security that helps to detect and mitigate certain types of

```bash
app.get("/flag", (req, res) => {
    res.status(400).send("you have to POST the flag this time >:)");
});

app.post("/flag", (req, res) => {
    if (req.cookies.adminpw === adminpw) {
        res.send(flag);
    } else {
        res.status(400).send("no hacking allowed");
    }
});
```

**Expected:** we see this: In here, the flag is in /flag route, and we need to send a POST request and cookie adminpw.

### 3. Enumeration (command 3)

In this challenge, we can download a file: Let's look at that JavaScript source code file! TL;DR: The source code is very same as another web challenge: metaverse. In line 31 - 41, we see this: In here, the flag is in /flag route, and we need to send a POST request and cookie adminpw. In line 43 - 49, we see this: As you can see, the web application set a CSP (Content Security Policy). Content Security Policy (CSP) is an added layer of security that helps to detect and mitigate certain types of

```bash
app.use((req, res, next) => {
    res.set(
        "Content-Security-Policy",
        "default-src 'none'; script-src 'unsafe-inline'"
    );
    next();
});
```

**Expected:** we see this: In here, the flag is in /flag route, and we need to send a POST request and cookie adminpw.

## Placeholders to review

`HKT`, `POST`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
