# Classified Transmission — HTTP Headers

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A42D4FA6E2356062`
> Repository: Nate-br/ethiopian-ctf-writeups
> Original path: BunaByte/web/Classified Transmission — HTTP Headers.md
> Source: https://github.com/Nate-br/ethiopian-ctf-writeups/blob/d4d7fb1eb4726f6088db6b8db57db8802e6d1712/BunaByte/web/Classified%20Transmission%20—%20HTTP%20Headers.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** BunaByte
**Difficulty:** 

## Description

The page displays a "Classified Transmission" theme with clues: "The page is empty, yet something lingers in the static" "Not all secrets are written some are carried in the spaces between" "What does the courier hide in the envelope?" Key hint: *"The courier doesn't just deliver the letter—sometimes the envelope itself contains the secret. What else travels with every message across the wire?"* This strongly suggests looking at HTTP headers — the "envelope" that carries every web response.

## Concept

The page displays a "Classified Transmission" theme with clues: "The page is empty, yet something lingers in the static" "Not all secrets are written some are carried in the spaces between" "What does the courier hide in the envelope?" Key hint: *"The courier doesn't just deliver the letter—sometimes the envelope itself contains the secret. What else travels with every message across the wire?"* This strongly suggests looking at HTTP headers — the "envelope" that carries every web response.

## Objective

Author: mr.p4rr0t • Tag: #mr.p4rr0t A "Classified Transmission" themed page with an empty body — but something lingers in the spaces between. The secret is carried in the envelope, not the letter. Target: https://1a7f612f0f9949d41ea1cad2ce180846.bunabyte.com/

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Reconnaissance
- Reconnaissance (command 2)
- Solution

## Tools

curl

## Phases

### recon: Reconnaissance

Fetch the page and dump the response headers: Standard headers (not useful): Custom header found: The header name x-session-flag is a dead giveaway that this contains the flag.

```bash
curl -s -D- https://1a7f612f0f9949d41ea1cad2ce180846.bunabyte.com/
```

**Expected:** x-session-flag: [REDACTED]

### recon: Reconnaissance (command 2)

Fetch the page and dump the response headers: Standard headers (not useful): Custom header found: The header name x-session-flag is a dead giveaway that this contains the flag.

Documented artifact:
HTTP/2 200
content-type: text/html; charset=utf-8
server: Vercel
x-vercel-cache: HIT

**Expected:** x-session-flag: [REDACTED]

### exploitation: Solution

1. Inspect the HTTP response headers (see above) — curl -D- prints headers, or use browser DevTools (F12 → Network tab). 2. Decode the flag. The value [REDACTED] is base64-encoded: Output:

```bash
echo "[REDACTED]" | base64 -d
```

**Expected:** [REDACTED]

## Lessons Learned

- HTTP header inspection — always check response headers, especially custom x-* ones, when looking for hidden data.
- Base64 recognition — many CTF flags are base64-encoded; the character set [A-Za-z0-9+/=] is a giveaway.
- Metaphor interpretation — "the envelope" = HTTP headers, "the courier" = the HTTP protocol, "spaces between" = the non-visible parts of the response.
- Tools — curl -D- shows headers; browser DevTools (F12 → Network tab) shows all response headers too.
- This flag was independently recovered during the [[BunaByte Vulnerability Assessment]] (found in the x-session-flag response header).

## Source

- Repository: `Nate-br/ethiopian-ctf-writeups`
- Path: `BunaByte/web/Classified Transmission — HTTP Headers.md`
- Commit: `d4d7fb1eb4726f6088db6b8db57db8802e6d1712`
- URL: https://github.com/Nate-br/ethiopian-ctf-writeups/blob/d4d7fb1eb4726f6088db6b8db57db8802e6d1712/BunaByte/web/Classified%20Transmission%20—%20HTTP%20Headers.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
