# Silent Crawl — robots.txt

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B4521DB989CF57F1`
> Repository: Nate-br/ethiopian-ctf-writeups
> Original path: BunaByte/web/Silent Crawl — robots.txt.md
> Source: https://github.com/Nate-br/ethiopian-ctf-writeups/blob/d4d7fb1eb4726f6088db6b8db57db8802e6d1712/BunaByte/web/Silent%20Crawl%20—%20robots.txt.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** BunaByte
**Difficulty:** 

## Description

The challenge title "Silent Crawl" and description "think like a crawler" are hints to check robots.txt — the file crawlers read to learn which paths to ignore.

## Concept

The challenge title "Silent Crawl" and description "think like a crawler" are hints to check robots.txt — the file crawlers read to learn which paths to ignore.

## Objective

Reproduce the documented solution for Silent Crawl — robots.txt and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Reconnaissance
- Reconnaissance (command 2)
- Solution
- Solution (command 2)

## Tools

curl, file

## Phases

### recon: Reconnaissance

Check robots.txt — every web challenge should start here: Result:

```bash
curl https://zmlyc3qty2hhbgxlbmdllxdlyg.bunabyte.com/robots.txt
```

### recon: Reconnaissance (command 2)

Check robots.txt — every web challenge should start here: Result:

Documented artifact:
User-agent: *
Disallow: /admin/
Disallow: /backup/
Disallow: /internal/
Disallow: /dev-secret/

### exploitation: Solution

1. Visit the disallowed paths (The -L flag follows redirects — the paths redirect from /admin/ to /admin without a trailing slash.) What each path returns: /admin/ → Fake admin login page (not real) /internal/ → "Access Restricted" message /dev-secret/ → 404 NOT_FOUND /backup/ → "Directory Listing Forbidden" page with a SYSTEM NOTE The /backup/ page is the important one. It contains a hidden clue: "System Note: Warning - Last updated 2026-03-25. Exposed Path: dev-secret/config.json" 2. Fetch the

```bash
curl -L https://zmlyc3qty2hhbgxlbmdllxdlyg.bunabyte.com/admin/
curl -L https://zmlyc3qty2hhbgxlbmdllxdlyg.bunabyte.com/backup/
curl -L https://zmlyc3qty2hhbgxlbmdllxdlyg.bunabyte.com/internal/
curl -L https://zmlyc3qty2hhbgxlbmdllxdlyg.bunabyte.com/dev-secret/
```

**Expected:** [REDACTED]

### exploitation: Solution (command 2)

1. Visit the disallowed paths (The -L flag follows redirects — the paths redirect from /admin/ to /admin without a trailing slash.) What each path returns: /admin/ → Fake admin login page (not real) /internal/ → "Access Restricted" message /dev-secret/ → 404 NOT_FOUND /backup/ → "Directory Listing Forbidden" page with a SYSTEM NOTE The /backup/ page is the important one. It contains a hidden clue: "System Note: Warning - Last updated 2026-03-25. Exposed Path: dev-secret/config.json" 2. Fetch the

```bash
curl https://zmlyc3qty2hhbgxlbmdllxdlyg.bunabyte.com/dev-secret/config.json
```

**Expected:** [REDACTED]

### exploitation: Solution (command 3)

1. Visit the disallowed paths (The -L flag follows redirects — the paths redirect from /admin/ to /admin without a trailing slash.) What each path returns: /admin/ → Fake admin login page (not real) /internal/ → "Access Restricted" message /dev-secret/ → 404 NOT_FOUND /backup/ → "Directory Listing Forbidden" page with a SYSTEM NOTE The /backup/ page is the important one. It contains a hidden clue: "System Note: Warning - Last updated 2026-03-25. Exposed Path: dev-secret/config.json" 2. Fetch the

Documented artifact:
{
  "api_endpoint": "https://api.cloudnova.internal/v1",
  "debug_mode": true,
  "system_status": "operational",
  "auth_token_format": "base64",
  "flag": "[REDACTED]"
}

**Expected:** [REDACTED]

## Lessons Learned

- Always start web challenges with robots.txt — disallowed paths often point to admin areas, backups, or internal tooling.
- Not every disallowed path is a dead end; the interesting one may contain a clue pointing to another path.
- JSON config files are a common hiding spot for encoded flags; watch for fields that hint at encoding (auth_token_format: base64).
- curl -L follows the trailing-slash redirects, so checking both /path/ and /path matters.

## Source

- Repository: `Nate-br/ethiopian-ctf-writeups`
- Path: `BunaByte/web/Silent Crawl — robots.txt.md`
- Commit: `d4d7fb1eb4726f6088db6b8db57db8802e6d1712`
- URL: https://github.com/Nate-br/ethiopian-ctf-writeups/blob/d4d7fb1eb4726f6088db6b8db57db8802e6d1712/BunaByte/web/Silent%20Crawl%20—%20robots.txt.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
