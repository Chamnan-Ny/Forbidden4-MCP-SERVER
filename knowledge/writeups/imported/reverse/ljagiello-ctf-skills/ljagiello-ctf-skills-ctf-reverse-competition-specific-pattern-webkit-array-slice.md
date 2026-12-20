# CTF Reverse - Competition-Specific Patterns (Part 3) - WebKit Array.slice OOB CVE-2016-4622 (Codegate 2019)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-15287C19C4360CF6`
> Repository: ljagiello/ctf-skills
> Original path: ctf-reverse/patterns-ctf-3.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/patterns-ctf-3.md#webkit-arrayslice-oob-cve-2016-4622-codegate-2019
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Challenge ships a WebKit binary with the isJSArray(thisObj) && length == toLength(...) bounds check commented out inside ArrayPrototype.cpp. Array.prototype.slice then reads beyond the backing store, giving OOB into adjacent JS objects. Chain Saelo's addrof / fakeobj primitives to obtain arbitrary read/write in the JS heap, then pivot to native code via a fake StructureID.

## Concept

Apply the documented WebKit Array.slice OOB CVE-2016-4622 (Codegate 2019) technique when a challenge shows the same pattern.

## Objective

Apply the documented WebKit Array.slice OOB CVE-2016-4622 (Codegate 2019) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed.

## Indicators

- Challenge ships a WebKit binary with the isJSArray(thisObj) && length == toLength(...) bounds check commented out inside ArrayPrototype.cpp. Array.prototype.slice then reads beyond
- WebKit Array.slice OOB CVE-2016-4622 (Codegate 2019)

## Phases

### analysis: Recognize WebKit Array.slice OOB CVE-2016-4622 (Codegate 2019)

Challenge ships a WebKit binary with the isJSArray(thisObj) && length == toLength(...) bounds check commented out inside ArrayPrototype.cpp. Array.prototype.slice then reads beyond the backing store, giving OOB into adjacent JS objects. Chain Saelo's addrof / fakeobj primitives to obtain arbitrary read/write in the JS heap, then pivot to native code via a fake StructureID.

### exploitation: WebKit Array.slice OOB CVE-2016-4622 (Codegate 2019)

Apply the documented webkit array.slice oob cve-2016-4622 (codegate 2019) technique with challenge-specific parameters and inspect the result.

```javascript
let oob = new Array(8);
let victim = {a: 1};
let leak = oob.slice(-1, oob.length + 16)[0];  // reads past backing store
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-reverse/patterns-ctf-3.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/patterns-ctf-3.md#webkit-arrayslice-oob-cve-2016-4622-codegate-2019

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
