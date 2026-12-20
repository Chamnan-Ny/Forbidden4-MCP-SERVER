# CTF Web - Client-Side Attacks - Shadow DOM XSS

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9114417D19C5D7B3`
> Repository: ljagiello/ctf-skills
> Original path: ctf-web/client-side.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-web/client-side.md#shadow-dom-xss
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Closed Shadow DOM exfiltration (Pragyan 2026): Wrap attachShadow in a Proxy to capture shadow root references: Indirect eval scope escape: (0,eval)('code') escapes with(document) scope restrictions.

## Concept

Apply the documented Shadow DOM XSS technique when a challenge shows the same pattern.

## Objective

Apply the documented Shadow DOM XSS technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed.

## Indicators

- Closed Shadow DOM exfiltration (Pragyan 2026): Wrap attachShadow in a Proxy to capture shadow root references: Indirect eval scope escape: (0,eval)('code') escapes with(document) s
- Shadow DOM XSS

## Phases

### analysis: Recognize Shadow DOM XSS

Closed Shadow DOM exfiltration (Pragyan 2026): Wrap attachShadow in a Proxy to capture shadow root references: Indirect eval scope escape: (0,eval)('code') escapes with(document) scope restrictions.

### exploitation: Shadow DOM XSS

Apply the documented shadow dom xss technique with challenge-specific parameters and inspect the result.

```javascript
var _r, _o = Element.prototype.attachShadow;
Element.prototype.attachShadow = new Proxy(_o, {
  apply: (t, a, b) => { _r = Reflect.apply(t, a, b); return _r; }
});
// After target script creates shadow DOM, _r contains the root
```

### analysis: Shadow DOM XSS (implementation 2)

Apply the documented shadow dom xss technique with challenge-specific parameters and inspect the result.

Documented artifact:

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-web/client-side.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-web/client-side.md#shadow-dom-xss

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
