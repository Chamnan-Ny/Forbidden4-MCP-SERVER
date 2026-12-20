# caas

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D5B07CDF0B66D0C0`
> Repository: Dvd848/CTFs
> Original path: 2021_picoCTF_redpwn/caas.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_picoCTF_redpwn/caas.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `command_injection`
**Platform:** picoCTF
**Difficulty:** 

## Description

Now presenting cowsay as a service A Javascript file was attached:

## Concept

Now presenting cowsay as a service A Javascript file was attached:

## Objective

Reproduce the documented solution for caas and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

curl, file

## Phases

### exploitation: Solution

Visiting the attached website, we see the following page: Let's try it: Indeed, looks like cowsay as a service. According to the implementation, the code calls: So we can try to perform a command injection by sneaking in an additional command after ending the current one with a ;.

Documented artifact:
Cowsay as a Service
Make a request to the following URL to cowsay your message:
https://caas.mars.picoctf.net/cowsay/{message}

**Expected:** we see the following page: Let's try it: Indeed, looks like cowsay as a service.

### exploitation: Solution (command 2)

Visiting the attached website, we see the following page: Let's try it: Indeed, looks like cowsay as a service. According to the implementation, the code calls: So we can try to perform a command injection by sneaking in an additional command after ending the current one with a ;.

```bash
┌──(user@kali)-[/media/sf_CTFs/pico/caas]
└─$ curl https://caas.mars.picoctf.net/cowsay/test
 ______

 ------
        \   ^__^
         \  (oo)\_______
            (__)\       )\/\
                ||----w |
                ||     ||
```

**Expected:** we see the following page: Let's try it: Indeed, looks like cowsay as a service.

### exploitation: Solution (command 3)

Visiting the attached website, we see the following page: Let's try it: Indeed, looks like cowsay as a service. According to the implementation, the code calls: So we can try to perform a command injection by sneaking in an additional command after ending the current one with a ;.

```javascript
exec(`/usr/games/cowsay ${req.params.message}`
```

**Expected:** we see the following page: Let's try it: Indeed, looks like cowsay as a service.

## Source

- Repository: `Dvd848/CTFs`
- Path: `2021_picoCTF_redpwn/caas.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_picoCTF_redpwn/caas.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
