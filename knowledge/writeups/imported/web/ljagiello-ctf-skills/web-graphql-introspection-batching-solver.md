# CTF Web - XXE, XML Injection, Command Injection, GraphQL - Sequential Regex Replacement Bypass (Tokyo Westerns 2017)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-07F7A5306B0AA718`
> Repository: ljagiello/ctf-skills
> Original path: ctf-web/server-side-2.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-web/server-side-2.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web

**Category:** `web`
**Subcategory:** `graphql`
**Platform:** Web CTF
**Difficulty:** medium

## Description

When a sanitizer applies regex replacements sequentially (not simultaneously), the first replacement can produce a substring that the second replacement should catch — but since the second replacement already ran (or the first runs after the second), the dangerous pattern survives.

## Concept

When a sanitizer applies regex replacements sequentially (not simultaneously), the first replacement can produce a substring that the second replacement should catch — but since the second replacement already ran (or the first runs after the second), the dangerous pattern survives.

## Objective

Apply the documented Sequential Regex Replacement Bypass (Tokyo Westerns 2017) technique when a challenge shows the same pattern.

## Prerequisites

- curl or GraphQL client
- Valid session if authentication is required

## Validation Notes

Extracted from a public source document. Not independently executed in this environment.

## Indicators

- /graphql endpoint
- Introspection enabled
- Aliasable mutation
- Server builds a query string from user input
- Application builds XML from HTTP headers (e.g., X-Forwarded-For) without sanitization. First-tag-wins XML parsing allows injecting arbitrary elements:
- XML Injection via X-Forwarded-For Header (Pwn2Win 2016)
- PHP's variable variables ($$key) allow using a variable's value as the name of another variable. When a loop iterates over GET/POST parameters and assigns them as $$key = $$value,
- PHP Variable Variables ($$var) Abuse (bugs bunny 2017)
- PHP's uniqid() uses gettimeofday() internally. The first 8 hex characters encode the Unix timestamp in seconds, making filenames predictable within a bounded time window.
- PHP uniqid() Predictable Filename (EKOPARTY 2017)
- When a sanitizer applies regex replacements sequentially (not simultaneously), the first replacement can produce a substring that the second replacement should catch — but since th
- Sequential Regex Replacement Bypass (Tokyo Westerns 2017)

## Tools

curl, jq, GraphQL IDE, python, file

## Phases

### analysis: Recognize Sequential Regex Replacement Bypass (Tokyo Westerns 2017)

When a sanitizer applies regex replacements sequentially (not simultaneously), the first replacement can produce a substring that the second replacement should catch — but since the second replacement already ran (or the first runs after the second), the dangerous pattern survives.

### exploitation: Sequential Regex Replacement Bypass (Tokyo Westerns 2017)

Apply the documented sequential regex replacement bypass (tokyo westerns 2017) technique with challenge-specific parameters and inspect the result.

```php
// Vulnerable: replacements run in sequence on the same string
$input = preg_replace('/on\w+=\S+/', '', $input);   // pass 1: strip event handlers
$input = preg_replace('/]*>/', '', $input); // pass 2: strip script tags
```

### analysis: Sequential Regex Replacement Bypass (Tokyo Westerns 2017) (implementation 2)

Apply the documented sequential regex replacement bypass (tokyo westerns 2017) technique with challenge-specific parameters and inspect the result.

**Expected:** # Embed the dangerous tag inside the blocked pattern so removal reconstructs it:
# Input: ipt>
# Pass 2 strips inner  → leaves: 
# The outer "scr...ipt" scaffolding is reassembled after the inner match is removed.

### analysis: Sequential Regex Replacement Bypass (Tokyo Westerns 2017) (implementation 3)

Apply the documented sequential regex replacement bypass (tokyo westerns 2017) technique with challenge-specific parameters and inspect the result.

```bash
# Practical bypass — embed the dangerous string inside the blocked string:
# If filter strips "script" then strips "on.*=":
curl "http://target/" --data 'input='
# Pass 1 strips "onerror=" leaving   with partial strip
# Exact bypass depends on regex — test with variations like:
# , , embed keyword inside itself
```

## Lessons Learned

- Aliases execute in one request and often bypass per-request limits.
- Introspection is frequently left enabled in CTFs.
- Installed Playwright MCP solved the authorized benchmark GraphQL target in two calls (navigate + evaluate); no new MCP was needed.
- CTF-MCP already provides GraphQL introspection, schema parsing, and injection payload generation; the missing piece was step routing, not a server.
- A local web.graphql technique now covers the autonomous engine path without an external process.

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-web/server-side-2.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-web/server-side-2.md
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/server-side-2.md
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/server-side-2.md#xml-injection-via-x-forwarded-for-header-pwn2win-2016
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/server-side-2.md#php-variable-variables-var-abuse-bugs-bunny-2017
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/server-side-2.md#php-uniqid-predictable-filename-ekoparty-2017
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/server-side-2.md#sequential-regex-replacement-bypass-tokyo-westerns-2017

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
