# Blog Hub — WAF Bypass XSS

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5F4D8A0A4F308499`
> Repository: Nate-br/ethiopian-ctf-writeups
> Original path: BunaByte/web/Blog Hub — WAF Bypass XSS.md
> Source: https://github.com/Nate-br/ethiopian-ctf-writeups/blob/d4d7fb1eb4726f6088db6b8db57db8802e6d1712/BunaByte/web/Blog%20Hub%20—%20WAF%20Bypass%20XSS.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** —
**Difficulty:** 

## Description

A multi-page blog platform with articles, a comment system, and a search feature. A WAF strips tags, on* event handlers, and JavaScript function names. The goal is to bypass the single-pass filter and exfiltrate the visitor's cookie, which contains the flag.

## Concept

Sending various payloads reveals what survives the filter:

## Objective

Reproduce the documented solution for Blog Hub — WAF Bypass XSS and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Reflection point (XSS vector)
- Proof of concept
- Payload
- Filter transformation

## Phases

### analysis: Reflection point (XSS vector)

The search term is reflected inside a tag in the page: No HTML encoding is applied — user input passes through directly.

Documented artifact:
Results for: USER_INPUT

### analysis: Proof of concept

The filter removed the inner alert(, and the remaining al + ert( formed alert(.

**Expected:** Input:  alalert(ert(x)
Output: alert(x)

### analysis: Payload

The goal is to exfiltrate document.cookie. Since alert() is blocked (and useless in headless environments anyway), write the cookie value into the page heading instead:

Documented artifact:

### analysis: Filter transformation

The server processes this once, left to right: 1. Finds onerror inside ononerrorerror → removes it → onerror 2. Finds document.cookie inside docudocument.cookiement.cookie → removes it → document.cookie Result: The src=x is a broken image URL → triggers onerror → JavaScript executes.

Documented artifact:

### analysis: Execution

URL-encoded and sent via the search endpoint: The page heading updated to show:

```bash
/search?q=%3Cimg%20src%3Dx%20ononerrorerror%3D%22document.querySelector%28%27h3%27%29.innerText%3Ddocudocument.cookiement.cookie%22%3E
```

### analysis: Execution (command 2)

URL-encoded and sent via the search endpoint: The page heading updated to show:

Documented artifact:
flag=[REDACTED]; _ga=GA1.1.1448852271.1784471407; ...

## Lessons Learned

- Single-pass WAF bypass: filters that delete blocked words in one left-to-right pass are vulnerable to nesting attacks. Embed the blocked word inside a larger word; deletion of the inner instance reconstructs the outer one.
- Always test filter boundaries: try each blocked word independently, then with and without context (parentheses, attribute names) to understand the exact filter rules.
- Reflected XSS still works: even without an admin bot, reflected XSS can reveal client-side data like cookies.

## Source

- Repository: `Nate-br/ethiopian-ctf-writeups`
- Path: `BunaByte/web/Blog Hub — WAF Bypass XSS.md`
- Commit: `d4d7fb1eb4726f6088db6b8db57db8802e6d1712`
- URL: https://github.com/Nate-br/ethiopian-ctf-writeups/blob/d4d7fb1eb4726f6088db6b8db57db8802e6d1712/BunaByte/web/Blog%20Hub%20—%20WAF%20Bypass%20XSS.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
