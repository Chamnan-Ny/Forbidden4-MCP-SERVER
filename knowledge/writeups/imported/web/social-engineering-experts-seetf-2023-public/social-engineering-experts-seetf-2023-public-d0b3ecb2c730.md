# ezXXE

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-86EAB6576CA8A364`
> Repository: Social-Engineering-Experts/SEETF-2023-Public
> Original path: challs/web/ezxxe/README.md
> Source: https://github.com/Social-Engineering-Experts/SEETF-2023-Public/blob/2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1/challs/web/ezxxe/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xxe`
**Platform:** SEETF 2023 Public
**Difficulty:** 

## Description

Nobody: Absolutely nobody: Not a single soul: Chinese CTF challenge names: ez easy baby

## Concept

Nobody: Absolutely nobody: Not a single soul: Chinese CTF challenge names: ez easy baby

## Objective

Reproduce the documented solution for ezXXE and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

file

## Phases

### exploitation: Solution

First of all, where *is* the flag? We can see that it is in our session itself. Since FileStore is used for session storage, our session data would be stored in local files. Our goal would thus be to exploit the XXE vulnerability to read the flag from our session file. The name of this file can be inferred from the cookie value - for example, if this is our cookie: then our session file is ./sessions/XD_gksHWWDvIk_KQDW8BNfU9elC14d8k.json. The difficult part is getting around various restrictions

```javascript
const FLAG = process.env.FLAG || "<REDACTED_FLAG>"
delete process.env.FLAG

...

app.use((req, res, next) => {
    if (!req.session.flag) {
        req.session.flag = FLAG
    }
    next()
})
```

### exploitation: Solution (command 2)

First of all, where *is* the flag? We can see that it is in our session itself. Since FileStore is used for session storage, our session data would be stored in local files. Our goal would thus be to exploit the XXE vulnerability to read the flag from our session file. The name of this file can be inferred from the cookie value - for example, if this is our cookie: then our session file is ./sessions/XD_gksHWWDvIk_KQDW8BNfU9elC14d8k.json. The difficult part is getting around various restrictions

```javascript
app.use(session({
    store: new FileStore(),
    secret: <REDACTED_SECRET>'hex'),
    resave: false,
    saveUninitialized: false,
}))
```

### exploitation: Solution (command 3)

First of all, where *is* the flag? We can see that it is in our session itself. Since FileStore is used for session storage, our session data would be stored in local files. Our goal would thus be to exploit the XXE vulnerability to read the flag from our session file. The name of this file can be inferred from the cookie value - for example, if this is our cookie: then our session file is ./sessions/XD_gksHWWDvIk_KQDW8BNfU9elC14d8k.json. The difficult part is getting around various restrictions

Documented artifact:
connect.sid=s:XD_gksHWWDvIk_KQDW8BNfU9elC14d8k.3gzH330M/MojLBfMqTnyQDXWeW/tofxWED9SOdDxdxg

## Source

- Repository: `Social-Engineering-Experts/SEETF-2023-Public`
- Path: `challs/web/ezxxe/README.md`
- Commit: `2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1`
- URL: https://github.com/Social-Engineering-Experts/SEETF-2023-Public/blob/2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1/challs/web/ezxxe/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
