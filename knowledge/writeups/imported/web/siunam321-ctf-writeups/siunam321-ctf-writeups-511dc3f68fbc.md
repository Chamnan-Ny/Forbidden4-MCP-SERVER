# california-state-police

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E1FD71227A22557D`
> Repository: siunam321/CTF-Writeups
> Original path: LA-CTF-2023/Web/california-state-police/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/LA-CTF-2023/Web/california-state-police/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** LA CTF 2023
**Difficulty:** 

## Description

Overall difficulty for me (From 1-10 stars): ★★★★★★★★★☆ 40 solves / 480 points

## Concept

Overall difficulty for me (From 1-10 stars): ★★★★★★★★★☆ 40 solves / 480 points

## Objective

Reproduce the documented solution for california-state-police and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Enumeration
- Enumeration (command 2)
- Enumeration (command 3)

## Tools

file

## Phases

### enumeration: Enumeration

In this challenge, we can download a file: Let's look at that JavaScript source code file! TL;DR: The source code is very same as another web challenge: metaverse. In line 31 - 41, we see this: In here, the flag is in /flag route, and we need to send a POST request and cookie adminpw. In line 43 - 49, we see this: As you can see, the web application set a CSP (Content Security Policy). Content Security Policy (CSP) is an added layer of security that helps to detect and mitigate certain types of

```bash
┌[siunam♥earth]-(~/ctf/LA-CTF-2023/Web/california-state-police)-[2023.02.12|15:36:12(HKT)]
└> file index.js
index.js: JavaScript source, ASCII text
```

**Expected:** we see this: In here, the flag is in /flag route, and we need to send a POST request and cookie adminpw.

### enumeration: Enumeration (command 2)

In this challenge, we can download a file: Let's look at that JavaScript source code file! TL;DR: The source code is very same as another web challenge: metaverse. In line 31 - 41, we see this: In here, the flag is in /flag route, and we need to send a POST request and cookie adminpw. In line 43 - 49, we see this: As you can see, the web application set a CSP (Content Security Policy). Content Security Policy (CSP) is an added layer of security that helps to detect and mitigate certain types of

```js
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

### enumeration: Enumeration (command 3)

In this challenge, we can download a file: Let's look at that JavaScript source code file! TL;DR: The source code is very same as another web challenge: metaverse. In line 31 - 41, we see this: In here, the flag is in /flag route, and we need to send a POST request and cookie adminpw. In line 43 - 49, we see this: As you can see, the web application set a CSP (Content Security Policy). Content Security Policy (CSP) is an added layer of security that helps to detect and mitigate certain types of

```js
app.use((req, res, next) => {
    res.set(
        "Content-Security-Policy",
        "default-src 'none'; script-src 'unsafe-inline'"
    );
    next();
});
```

**Expected:** we see this: In here, the flag is in /flag route, and we need to send a POST request and cookie adminpw.

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `LA-CTF-2023/Web/california-state-police/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/LA-CTF-2023/Web/california-state-police/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
