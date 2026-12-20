# CTF Web - Client-Side Attacks - React-Controlled Input Programmatic Filling

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-87F2E9E138032A9B`
> Repository: ljagiello/ctf-skills
> Original path: ctf-web/client-side.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-web/client-side.md#react-controlled-input-programmatic-filling
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

React ignores direct .value assignment. Use native setter + events: Works for React, Vue, Angular. Essential for automated form filling via DevTools.

## Concept

Apply the documented React-Controlled Input Programmatic Filling technique when a challenge shows the same pattern.

## Objective

Apply the documented React-Controlled Input Programmatic Filling technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed.

## Indicators

- React ignores direct .value assignment. Use native setter + events: Works for React, Vue, Angular. Essential for automated form filling via DevTools.
- React-Controlled Input Programmatic Filling

## Phases

### analysis: Recognize React-Controlled Input Programmatic Filling

React ignores direct .value assignment. Use native setter + events: Works for React, Vue, Angular. Essential for automated form filling via DevTools.

### exploitation: React-Controlled Input Programmatic Filling

Apply the documented react-controlled input programmatic filling technique with challenge-specific parameters and inspect the result.

```javascript
const input = document.querySelector('input[placeholder="SDG{...}"]');
const nativeSetter = Object.getOwnPropertyDescriptor(
  window.HTMLInputElement.prototype, 'value'
).set;
nativeSetter.call(input, 'desired_value');
input.dispatchEvent(new Event('input', { bubbles: true }));
input.dispatchEvent(new Event('change', { bubbles: true }));
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-web/client-side.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-web/client-side.md#react-controlled-input-programmatic-filling

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
