# Source Code Treasure

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-337866E6CC001F77`
> Repository: Nate-br/ethiopian-ctf-writeups
> Original path: BunaByte/web/Source Code Treasure.md
> Source: https://github.com/Nate-br/ethiopian-ctf-writeups/blob/d4d7fb1eb4726f6088db6b8db57db8802e6d1712/BunaByte/web/Source%20Code%20Treasure.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** BunaByte
**Difficulty:** 

## Description

The page source contains an HTML comment hinting at scripts, and two JavaScript files each hold a piece of the flag. Decoy "fake flags" are scattered through both files to mislead.

## Concept

The page source contains an HTML comment hinting at scripts, and two JavaScript files each hold a piece of the flag. Decoy "fake flags" are scattered through both files to mislead.

## Objective

Reproduce the documented solution for Source Code Treasure and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Reconnaissance
- Reconnaissance (command 2)
- Solution
- Solution (command 2)

## Tools

curl, strings

## Phases

### recon: Reconnaissance

Fetch the page source: Key findings in HTML: 1. HTML comment: "Sometimes scripts speak louder than HTML" → hints to check JavaScript files. 2. Two JS files loaded:

```bash
curl -s https://c2vjb25kyxj5lwnoywxszw5nzs13zwi.bunabyte.com/
```

### recon: Reconnaissance (command 2)

Fetch the page source: Key findings in HTML: 1. HTML comment: "Sometimes scripts speak louder than HTML" → hints to check JavaScript files. 2. Two JS files loaded:

Documented artifact:

### exploitation: Solution

1. Analyze app.js Found in app.js: Key observations: There's a decoy function _0xdecoyFlag returning a fake flag. PART 1 of the real flag is stored in _0xabc123. The comment confirms "Not everything is in one place". 2. Analyze utils.js Found in utils.js: Key observations: PART 2 of the real flag is stored in _0xdef456. Another fake flag (_0xfakeFlag) as a decoy. 3. Decode the flag parts Part 1 (from app.js): Part 2 (from utils.js): Combined flag: 4. Decode the fake flags (decoys) This fake flag

```bash
curl -s https://c2vjb25kyxj5lwnoywxszw5nzs13zwi.bunabyte.com/app.js?v=2
```

**Expected:** [REDACTED]
...
[REDACTED]
...
[REDACTED]
...
[REDACTED]

### exploitation: Solution (command 2)

1. Analyze app.js Found in app.js: Key observations: There's a decoy function _0xdecoyFlag returning a fake flag. PART 1 of the real flag is stored in _0xabc123. The comment confirms "Not everything is in one place". 2. Analyze utils.js Found in utils.js: Key observations: PART 2 of the real flag is stored in _0xdef456. Another fake flag (_0xfakeFlag) as a decoy. 3. Decode the flag parts Part 1 (from app.js): Part 2 (from utils.js): Combined flag: 4. Decode the fake flags (decoys) This fake flag

```javascript
function _0xdecoyFlag() {
  return "[REDACTED]";  // FAKE FLAG
}

// --- PART 1 (REAL) ---
const _0xabc123 = "[REDACTED]"; // First half of the real flag
// Not everything is in one place
```

**Expected:** [REDACTED]
...
[REDACTED]
...
[REDACTED]
...
[REDACTED]

### exploitation: Solution (command 3)

1. Analyze app.js Found in app.js: Key observations: There's a decoy function _0xdecoyFlag returning a fake flag. PART 1 of the real flag is stored in _0xabc123. The comment confirms "Not everything is in one place". 2. Analyze utils.js Found in utils.js: Key observations: PART 2 of the real flag is stored in _0xdef456. Another fake flag (_0xfakeFlag) as a decoy. 3. Decode the flag parts Part 1 (from app.js): Part 2 (from utils.js): Combined flag: 4. Decode the fake flags (decoys) This fake flag

```bash
curl -s https://c2vjb25kyxj5lwnoywxszw5nzs13zwi.bunabyte.com/utils.js?v=2
```

**Expected:** [REDACTED]
...
[REDACTED]
...
[REDACTED]
...
[REDACTED]

## Lessons Learned

- Source code inspection — always view the page source (Ctrl+U) and check for HTML comments that hint at hidden content.
- JavaScript analysis — when comments hint at scripts, check all linked JS files for hidden data.
- Decoy recognition — not everything you find is real. The fake flags ([REDACTED]) appeared in both files to mislead; the real flag was split across two files.
- Base64 decoding — the flag parts were base64-encoded; always try base64 decoding on suspicious strings.
- Split data — flags can be split across multiple files:
- app.js: [REDACTED] ([REDACTED])
- utils.js: [REDACTED] ([REDACTED])
- Obfuscation techniques — variable names like _0xabc123, _0xdef456 obscure the real data; focus on the values, not the names.

## Source

- Repository: `Nate-br/ethiopian-ctf-writeups`
- Path: `BunaByte/web/Source Code Treasure.md`
- Commit: `d4d7fb1eb4726f6088db6b8db57db8802e6d1712`
- URL: https://github.com/Nate-br/ethiopian-ctf-writeups/blob/d4d7fb1eb4726f6088db6b8db57db8802e6d1712/BunaByte/web/Source%20Code%20Treasure.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
