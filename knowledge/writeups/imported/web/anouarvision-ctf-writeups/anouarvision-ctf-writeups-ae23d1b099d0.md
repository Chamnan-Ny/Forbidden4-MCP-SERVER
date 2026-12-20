# Make a Wish

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8861E62AF50C6579`
> Repository: AnouarVision/ctf-writeups
> Original path: Olicyber/OIC/Web Security/19 - MakeAWish/writeup-en.md
> Source: https://github.com/AnouarVision/ctf-writeups/blob/dff6609cbff33e8f116a5157790641860c4357a0/Olicyber/OIC/Web%20Security/19%20-%20MakeAWish/writeup-en.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `prototype_pollution`
**Platform:** Unknown
**Difficulty:** 

## Description

I created the perfect blacklist! Nobody can bypass it A website that filters requests with a regex, but the blacklist can be bypassed by exploiting PHP's type juggling.

## Concept

The flag is printed only when preg_match() returns 0 (no match). The regex used is /.*/i, which means: At first glance it seems impossible to bypass: .* matches any string, even an empty one.

## Objective

Reproduce the documented solution for Make a Wish and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 1 — Source Code Analysis
- Step 3 — Exploitation
- Step 3 — Exploitation (command 2)
- Step 3 — Exploitation (command 3)

## Tools

burpsuite, curl

## Phases

### exploitation: Step 1 — Source Code Analysis

The flag is printed only when preg_match() returns 0 (no match). The regex used is /.*/i, which means: At first glance it seems impossible to bypass: .* matches any string, even an empty one.

**Expected:** returns 0 (no match).

### exploitation: Step 3 — Exploitation

Just like in the *C Style Login* challenge, we exploit PHP's behavior with [] in the parameter name to send an array instead of a string. Method 1 — URL in the browser: Visit directly: No need for Burp Suite — the [] syntax works directly in the URL. Method 2 — curl:

Documented artifact:
richiesta=ciao    →   $_GET['richiesta'] = "ciao"   (string → preg_match matches → NO flag)
richiesta[]=      →   $_GET['richiesta'] = []        (array  → preg_match false   → FLAG )

### exploitation: Step 3 — Exploitation (command 2)

Just like in the *C Style Login* challenge, we exploit PHP's behavior with [] in the parameter name to send an array instead of a string. Method 1 — URL in the browser: Visit directly: No need for Burp Suite — the [] syntax works directly in the URL. Method 2 — curl:

Documented artifact:
http://make-a-wish.challs.olicyber.it/?richiesta[]=

### exploitation: Step 3 — Exploitation (command 3)

Just like in the *C Style Login* challenge, we exploit PHP's behavior with [] in the parameter name to send an array instead of a string. Method 1 — URL in the browser: Visit directly: No need for Burp Suite — the [] syntax works directly in the URL. Method 2 — curl:

```bash
curl "http://make-a-wish.challs.olicyber.it/?richiesta[]="
```

### analysis: Step 4 — Output

The response contains the flag:

Documented artifact:
flag{...}

## Source

- Repository: `AnouarVision/ctf-writeups`
- Path: `Olicyber/OIC/Web Security/19 - MakeAWish/writeup-en.md`
- Commit: `dff6609cbff33e8f116a5157790641860c4357a0`
- URL: https://github.com/AnouarVision/ctf-writeups/blob/dff6609cbff33e8f116a5157790641860c4357a0/Olicyber/OIC/Web%20Security/19%20-%20MakeAWish/writeup-en.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
