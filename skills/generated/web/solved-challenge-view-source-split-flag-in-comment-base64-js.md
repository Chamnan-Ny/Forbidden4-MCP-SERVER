---
id: solved-challenge-view-source-split-flag-in-comment-base64-js
name: Solved challenge: View Source (split flag in comment + base64 JS)
description: A static page hides a flag in two pieces: one half in an HTML comment, the other half base64-encoded in a JavaScript constant. Viewing the source and decoding/reassembling recovers the flag. No server-side vulnerability is involved.
category: web
triggers: [view-source or developer-comment hint, no live target or server-side input, base64-looking string in inline js, solved, challenge, view, source, split, flag, comment]
tools: [curl, grep, base64, python3]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 50
network: true
validation: tested
source_playbook: learned-challenge-ch-9880293cb9
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: tested
---
# Solved challenge: View Source (split flag in comment + base64 JS)

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `learned-challenge-ch-9880293cb9.json` (`TECH-4F30A48E21322682`)
**Source validation:** `tested`

## When to use

- view-source or developer-comment hint
- no live target or server-side input
- base64-looking string in inline JS

## Steps

### 1. Read the full source, not the rendered page

Fetch or read the raw HTML and extract comments, script bodies, and hidden elements. Rendering hides comments and script constants.

```bash
curl -s http://TARGET/ | tee page.html; grep -n -o '<!--.*-->' page.html; grep -nE 'secret|base64|atob|flag' page.html
```

**Expected:** Comments and JS constants that are absent from the rendered view.

### 2. Decode base64 parts and reassemble the split flag

Base64-decode any suspicious JS constant and concatenate it with the comment fragment. The comment often supplies the prefix up to an underscore.

```bash
printf '%s' 'BASE64_BLOB' | base64 -d; echo; python3 -c "import base64; print(base64.b64decode('BASE64_BLOB').decode())"
```

**Expected:** Decoded text that completes the comment fragment into a full PREFIX{...} value.

### 3. Validate format and reassembly

Check the assembled value against the challenge flag regex, confirm brace balance, and decode twice to rule out transcription errors.

```bash
python3 -c "import re; f='PREFIX{...}'; print(bool(re.fullmatch(r'PREFIX\{[^}]+\}', f)), len(f))"
```

**Expected:** One complete flag matching the stated format.

## Placeholders to review

`TARGET`, `BASE64_BLOB`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
