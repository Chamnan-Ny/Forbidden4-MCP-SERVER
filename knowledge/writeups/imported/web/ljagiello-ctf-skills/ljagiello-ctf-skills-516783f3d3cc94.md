# CTF Web - Advanced Server-Side Techniques - Path Traversal: URL-Encoded Slash Bypass

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AFD8472ACA4BC3F8`
> Repository: ljagiello/ctf-skills
> Original path: ctf-web/server-side-advanced.md
> Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/server-side-advanced.md#exiftool-cve-2021-22204-djvu-perl-injection-0xfun-2026
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

U+2E2E (REVERSED QUESTION MARK, UTF-8: E2 B8 AE) normalizes to a period (U+002E, 0x2E) in some Python HTTP backends and Unicode normalization layers. Sending %E2%B8%AE%E2%B8%AE/flag.txt bypasses ASCII dot checks (.. blocked) while the resolved path becomes ../flag.txt.

## Concept

U+2E2E (REVERSED QUESTION MARK, UTF-8: E2 B8 AE) normalizes to a period (U+002E, 0x2E) in some Python HTTP backends and Unicode normalization layers. Sending %E2%B8%AE%E2%B8%AE/flag.txt bypasses ASCII dot checks (.. blocked) while the resolved path becomes ../flag.txt.

## Objective

Apply the documented Ruby Regexp.escape Multibyte Character Bypass (Square CTF 2017) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- Affected: ExifTool ≤ 12.23
- ExifTool CVE-2021-22204 — DjVu Perl Injection (0xFun 2026)
- (Go Go Cyber Ranger): Go validates len([]rune(input)) > 32 but copies len([]byte(input)) bytes.
- Go Rune/Byte Length Mismatch + Command Injection (VuwCTF 2025)
- (Schrödinger): Server extracts uploaded ZIP without checking symlinks.
- Zip Symlink Path Traversal (UTCTF 2024)
- U+2E2E (REVERSED QUESTION MARK, UTF-8: E2 B8 AE) normalizes to a period (U+002E, 0x2E) in some Python HTTP backends and Unicode normalization layers. Sending %E2%B8%AE%E2%B8%AE/fla
- Unicode Homoglyph Path Traversal U+2E2E (CSAW 2017)
- Ruby's Regexp.escape operates byte-by-byte. A %bf byte followed by %5c (backslash) forms a valid GBK/Big5 multibyte character, consuming the backslash. This leaves subsequent chara
- Ruby Regexp.escape Multibyte Character Bypass (Square CTF 2017)
- When an application filters /proc in file read parameters to prevent access to process information, /dev/fd provides an alternative path since it is a symlink to /proc/self/fd on L
- dev/fd Symlink to Bypass /proc Filter (Google CTF 2017)
- (PDFile, PascalCTF 2026): Upload endpoint filters keywords ("file", "flag", "etc") in uploaded XML, but external DTD fetched via HTTP is NOT filtered.
- XXE with External DTD Filter Bypass
- %2f bypass: Nginx route matching doesn't decode %2f but filesystem does:
- Path Traversal: URL-Encoded Slash Bypass

## Tools

python, exiftool, curl, file, wget

## Phases

### analysis: Recognize Path Traversal: URL-Encoded Slash Bypass

%2f bypass: Nginx route matching doesn't decode %2f but filesystem does:

### exploitation: Path Traversal: URL-Encoded Slash Bypass

Apply the documented path traversal: url-encoded slash bypass technique with challenge-specific parameters and inspect the result.

```bash
curl 'https://target/public%2f../nginx.conf'
# Nginx sees "/public%2f../nginx.conf" → matches /public/ route
# Filesystem resolves to /public/../nginx.conf → /nginx.conf
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-web/server-side-advanced.md`
- Commit: `b616f89fcc3ffe8a40fbb086429a3db2a3df0b32`
- URL: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/server-side-advanced.md#exiftool-cve-2021-22204-djvu-perl-injection-0xfun-2026
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/server-side-advanced.md
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/server-side-advanced.md#go-runebyte-length-mismatch-command-injection-vuwctf-2025
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/server-side-advanced.md#zip-symlink-path-traversal-utctf-2024
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/server-side-advanced.md#unicode-homoglyph-path-traversal-u2e2e-csaw-2017
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/server-side-advanced.md#ruby-regexpescape-multibyte-character-bypass-square-ctf-2017
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/server-side-advanced.md#devfd-symlink-to-bypass-proc-filter-google-ctf-2017
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/server-side-advanced.md#xxe-with-external-dtd-filter-bypass
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/server-side-advanced.md#path-traversal-url-encoded-slash-bypass

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
