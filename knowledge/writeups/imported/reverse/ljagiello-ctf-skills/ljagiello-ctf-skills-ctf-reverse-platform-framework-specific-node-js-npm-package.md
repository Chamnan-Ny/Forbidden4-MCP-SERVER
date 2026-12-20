# CTF Reverse - Platform & Framework-Specific Techniques - Node.js npm Package Runtime Introspection (RootAccess2026)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F60BC6134CE3A6E9`
> Repository: ljagiello/ctf-skills
> Original path: ctf-reverse/languages-platforms.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/languages-platforms.md#nodejs-npm-package-runtime-introspection-rootaccess2026
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `dynamic_analysis`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(RootAccess CLI): Obfuscated npm package with RC4 encoding, control flow flattening, and flag split across multiple fragments. Static analysis is impractical — use runtime introspection instead.

## Concept

Apply the documented Node.js npm Package Runtime Introspection (RootAccess2026) technique when a challenge shows the same pattern.

## Objective

Apply the documented Node.js npm Package Runtime Introspection (RootAccess2026) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed.

## Indicators

- (RootAccess CLI): Obfuscated npm package with RC4 encoding, control flow flattening, and flag split across multiple fragments. Static analysis is impractical — use runtime introspe
- Node.js npm Package Runtime Introspection (RootAccess2026)

## Phases

### analysis: Recognize Node.js npm Package Runtime Introspection (RootAccess2026)

(RootAccess CLI): Obfuscated npm package with RC4 encoding, control flow flattening, and flag split across multiple fragments. Static analysis is impractical — use runtime introspection instead.

### exploitation: Node.js npm Package Runtime Introspection (RootAccess2026)

Apply the documented node.js npm package runtime introspection (rootaccess2026) technique with challenge-specific parameters and inspect the result.

```javascript
#!/usr/bin/env node

// 1. Load obfuscated modules
const cryptoMod = require('target-package/dist/lib/crypto.js');
const vaultMod = require('target-package/dist/lib/vault.js');

// 2. Enumerate all exported properties
for (const mod of [cryptoMod, vaultMod]) {
    for (const key of Object.keys(mod)) {
        const obj = mod[key];
        console.log(`Export: ${key}`);
        // List all methods including hidden ones
        const props = Object.getOwnPropertyNames(obj);
        const proto = Object.getOwnPropertyNames(obj.prototype || {});
        console.log('  Own:', props);
        console.log('  Proto:', proto);
    }
}

// 3. Extract flag fragments
const Engine = cryptoMod.CryptoEngine;
const total = Engine.getTotalFragments();
let flag = '';
for (let i = 1; i  p.startsWith('__') || p.startsWith('_'));
console.log('Hidden methods:', hidden);
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-reverse/languages-platforms.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/languages-platforms.md#nodejs-npm-package-runtime-introspection-rootaccess2026

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
