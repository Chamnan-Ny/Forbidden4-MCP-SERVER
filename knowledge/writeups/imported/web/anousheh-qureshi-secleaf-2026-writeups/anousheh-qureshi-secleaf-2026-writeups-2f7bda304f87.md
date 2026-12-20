# SecLeaf CTF — Ledger

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D7CB95F6BA28B968`
> Repository: anousheh-qureshi/secleaf-2026-writeups
> Original path: web/Ledger.md
> Source: https://github.com/anousheh-qureshi/secleaf-2026-writeups/blob/8bdbec0f3c0b61d662dda69300d73599116a44f1/web/Ledger.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `jwt`
**Platform:** Unknown
**Difficulty:** 

## Description

The "Ledger" challenge presents a modern archive web application named "Ledger Room". While public archive records are freely accessible, privileged revisions containing sensitive investigation tokens are restricted. The application architecture utilizes an intermediary authorization gateway that inspects incoming requests before proxying them to an internal rendering backend. Due to an architectural HTTP Parameter Pollution (HPP) discrepancy: The authorization gateway evaluates user permissions based on the first occurrence of the view parameter. The downstream rendering engine resolves data based on the last occurrence of the view parameter. By supplying duplicate query parameters (?view=p

## Concept

Inspecting the client-side JavaScript bundle (/static/app.js):

## Objective

Reproduce the documented solution for SecLeaf CTF — Ledger and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 3. Source Code Review & Root Cause Analysis
- 4. Exploitation & Proof of Concept (PoC)

## Tools

curl, strings, file

## Phases

### exploitation: 3. Source Code Review & Root Cause Analysis

Inspecting the client-side JavaScript bundle (/static/app.js):

```javascript
'use strict';
// The archive client always requests its public view by default.
// The renderer selects the last supplied `view` while the gateway checks the first.
const output = document.getElementById('result');

async function show(path) {
  try {
    const response = await fetch(path, { credentials: 'same-origin' });
    output.textContent = `HTTP ${response.status}\n` + JSON.stringify(await response.json(), null, 2);
  } catch (error) { 
    output.textContent = String(error); 
  }
}

document.getElementById('load').addEventListener('click', () => show('/api/records/RD-947?view=public'));
document.getElementById('restricted').addEventListener('click', () => show('/api/records/RD-947?view=restricted'));
```

### exploitation: 4. Exploitation & Proof of Concept (PoC)

To bypass the authorization gate and extract the restricted record, craft a request containing duplicate view keys: 1. Gateway Check: Inspects view=public $\rightarrow$ Access Granted. 2. Renderer Handling: Evaluates view=restricted $\rightarrow$ Renders protected revision.

**Expected:** /api/records/RD-947?view=public&view=restricted

## Source

- Repository: `anousheh-qureshi/secleaf-2026-writeups`
- Path: `web/Ledger.md`
- Commit: `8bdbec0f3c0b61d662dda69300d73599116a44f1`
- URL: https://github.com/anousheh-qureshi/secleaf-2026-writeups/blob/8bdbec0f3c0b61d662dda69300d73599116a44f1/web/Ledger.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
