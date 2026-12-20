# CTF Web Field Notes - XXE Quick Reference

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-700E2608804611D7`
> Repository: ljagiello/ctf-skills
> Original path: ctf-web/field-notes.md
> Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/field-notes.md#sql-injection-quick-reference
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Filter bypass: hex \x3cscript\x3e, entities &#60;script&#62;, case mixing , event handlers. XSS dot-filter bypass: Decimal IP (1551576387 = {target_ip}) eliminates dots from URLs. JavaScript bracket notation (document["cookie"]) replaces dot property access. See client-side-advanced.md. Cross-origin cookie XSS: Set cookie with domain=.parent.tld from one subdomain to inject XSS payload rendered on a sibling subdomain. See client-side-advanced.md. AngularJS 1.x sandbox escape: Override String.prototype.charAt with trim to bypass AngularJS expression sandbox, then $eval arbitrary JS. See client-side.md.

## Concept

Filter bypass: hex \x3cscript\x3e, entities &#60;script&#62;, case mixing , event handlers. XSS dot-filter bypass: Decimal IP (1551576387 = {target_ip}) eliminates dots from URLs. JavaScript bracket notation (document["cookie"]) replaces dot property access. See client-side-advanced.md. Cross-origin cookie XSS: Set cookie with domain=.parent.tld from one subdomain to inject XSS payload rendered on a sibling subdomain. See client-side-advanced.md. AngularJS 1.x sandbox escape: Override String.prototype.charAt with trim to bypass AngularJS expression sandbox, then $eval arbitrary JS. See client-side.md.

## Objective

Apply the documented Path Traversal / LFI Quick Reference technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- Detection: Send ' — syntax error indicates SQLi
- SQL Injection Quick Reference
- Filter bypass: hex \x3cscript\x3e, entities &#60;script&#62;, case mixing , event handlers. XSS dot-filter bypass: Decimal IP (1551576387 = {target_ip}) eliminates dots from URLs.
- XSS Quick Reference
- Windows 8.3 short filename bypass: FILEFO~1.EXT short names bypass path filters that check the long filename. See server-side-advanced-2.md.
- Path Traversal / LFI Quick Reference
- Detection: {{7*7}} returns 49
- SSTI Quick Reference
- DNS rebinding for TOCTOU: https://lock.cmpxchg8b.com/rebinder.html
- SSRF Quick Reference
- When cat/head blocked: sed -n p flag.txt, awk '{print}', tac flag.txt
- Command Injection Quick Reference
- PHP filter:
- XXE Quick Reference

## Tools

exiftool, curl, python, git, file

## Phases

### analysis: Recognize XXE Quick Reference

PHP filter:

### exploitation: XXE Quick Reference

Apply the documented xxe quick reference technique with challenge-specific parameters and inspect the result.

Documented artifact:

]>
&xxe;

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-web/field-notes.md`
- Commit: `b616f89fcc3ffe8a40fbb086429a3db2a3df0b32`
- URL: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/field-notes.md#sql-injection-quick-reference
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/field-notes.md
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/field-notes.md#xss-quick-reference
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/field-notes.md#path-traversal-lfi-quick-reference
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/field-notes.md#ssti-quick-reference
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/field-notes.md#ssrf-quick-reference
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/field-notes.md#command-injection-quick-reference
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/field-notes.md#xxe-quick-reference

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
