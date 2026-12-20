# PayloadsAllTheThings Reference Index - Usage from agent (lazy on-demand clone)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4F24FA0609CA2768`
> Repository: ljagiello/ctf-skills
> Original path: ctf-web/pat-reference.md
> Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/pat-reference.md#search-recipes-bulk-pat
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Once cloned, these cover the most common CTF triage paths. All use example.com placeholders.

## Concept

Once cloned, these cover the most common CTF triage paths. All use example.com placeholders.

## Objective

Apply the documented Usage from agent (lazy on-demand clone) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- Once cloned, these cover the most common CTF triage paths. All use example.com placeholders.
- Search recipes (bulk PAT)
- Preferred (installer handles clone + symlink + verify):
- Installation
- Minimal on-demand clone (required snippet):
- Usage from agent (lazy on-demand clone)

## Tools

burpsuite, curl, file, git

## Phases

### analysis: Recognize Usage from agent (lazy on-demand clone)

Minimal on-demand clone (required snippet):

### exploitation: Usage from agent (lazy on-demand clone)

Apply the documented usage from agent (lazy on-demand clone) technique with challenge-specific parameters and inspect the result.

**Expected:** PAT_DIR="ctf-web/payloads/PayloadsAllTheThings"
[ -d "$PAT_DIR/.git" ] || git clone --depth 1 https://github.com/swisskyrepo/PayloadsAllTheThings.git "$PAT_DIR"

### analysis: Usage from agent (lazy on-demand clone) (implementation 2)

Apply the documented usage from agent (lazy on-demand clone) technique with challenge-specific parameters and inspect the result.

**Expected:** PAT_DIR="ctf-web/payloads/PayloadsAllTheThings"
FALLBACK="$HOME/.ctf-tools/PayloadsAllTheThings"
if [ ! -d "$PAT_DIR/.git" ] && [ ! -d "$FALLBACK/.git" ]; then
  git clone --depth 1 https://github.com/swisskyrepo/PayloadsAllTheThings.git "$PAT_DIR" 2>/dev/null \
    || git clone --depth 1 https://github.com/swisskyrepo/PayloadsAllTheThings.git "$FALLBACK"
  [ -d "$PAT_DIR/.git" ] || ln -sfn "$FALLBACK" "$PAT_DIR"
fi
ls "$PAT_DIR/XSS Injection" | head -5
ls "$PAT_DIR/SQL Injection" | head -5

### analysis: Usage from agent (lazy on-demand clone) (implementation 3)

Apply the documented usage from agent (lazy on-demand clone) technique with challenge-specific parameters and inspect the result.

```bash
grep -r "union select" "ctf-web/payloads/PayloadsAllTheThings/SQL Injection" | head
grep -r "onerror" "ctf-web/payloads/PayloadsAllTheThings/XSS Injection" | head
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-web/pat-reference.md`
- Commit: `b616f89fcc3ffe8a40fbb086429a3db2a3df0b32`
- URL: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/pat-reference.md#search-recipes-bulk-pat
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/pat-reference.md
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/pat-reference.md#installation
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/pat-reference.md#usage-from-agent-lazy-on-demand-clone

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
