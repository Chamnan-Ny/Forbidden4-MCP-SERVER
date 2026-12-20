# CTF Web - Client-Side Attacks - DOM XSS via jQuery Hashchange (Crypto-Cat)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CF112E90FA49673D`
> Repository: ljagiello/ctf-skills
> Original path: ctf-web/client-side.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-web/client-side.md#dom-xss-via-jquery-hashchange-crypto-cat
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** CTF Skills
**Difficulty:** 

## Description

jQuery's $() selector sink combined with location.hash source and hashchange event handler. Modern jQuery patches block direct $(location.hash) HTML injection, but iframe-triggered hashchange bypasses it.

## Concept

Apply the documented DOM XSS via jQuery Hashchange (Crypto-Cat) technique when a challenge shows the same pattern.

## Objective

Apply the documented DOM XSS via jQuery Hashchange (Crypto-Cat) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed.

## Indicators

- jQuery's $() selector sink combined with location.hash source and hashchange event handler. Modern jQuery patches block direct $(location.hash) HTML injection, but iframe-triggered
- DOM XSS via jQuery Hashchange (Crypto-Cat)

## Phases

### analysis: Recognize DOM XSS via jQuery Hashchange (Crypto-Cat)

jQuery's $() selector sink combined with location.hash source and hashchange event handler. Modern jQuery patches block direct $(location.hash) HTML injection, but iframe-triggered hashchange bypasses it.

### exploitation: DOM XSS via jQuery Hashchange (Crypto-Cat)

Apply the documented dom xss via jquery hashchange (crypto-cat) technique with challenge-specific parameters and inspect the result.

```javascript
$(window).on('hashchange', function() {
    var element = $(location.hash);
    element[0].scrollIntoView();
});
```

### analysis: DOM XSS via jQuery Hashchange (Crypto-Cat) (implementation 2)

Apply the documented dom xss via jquery hashchange (crypto-cat) technique with challenge-specific parameters and inspect the result.

Documented artifact:
'">

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-web/client-side.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-web/client-side.md#dom-xss-via-jquery-hashchange-crypto-cat

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
